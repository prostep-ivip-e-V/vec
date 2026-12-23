--[[
pandoc filter: turns the WordSource output of a Hugo specs section (word-source.html, see
layouts/specs/list.wordsource.html) into the structure of a VDA / PSI recommendation.

Input structure (one pair per exported page, in menu order):
  <hN id="rec-…" class="[unnumbered] [annex] [informative]">Page title</hN>
  <div class="page-content" data-level="N" data-page-id="rec-…" data-path="/…/">…</div>

What the filter does:
  - shifts the headings inside a page below the page heading (## → level N+1),
  - makes heading ids unique across pages (page id + "--" + heading id),
  - turns links between exported pages into internal links, and all other site links
    into absolute links to the ECAD-WIKI (metadata `site-url`),
  - resolves image paths against the built site (pandoc `--resource-path`),
  - applies the VDA paragraph styles; heading numbers come from the heading styles of the
    reference document (Word numbering), not from this filter,
  - formats unnumbered chapters, annexes and informative chapters.

Metadata (pandoc -M):
  site-url        e.g. https://ecad-wiki.prostep.org (no trailing slash)
  body-style      paragraph style for body text (default: VDA_Blocktext)
  unnumbered-style  heading style without number (default: Überschrift 1 ohne Nummer)
]]

local site_url = ""
local root_path = ""
local body_style = "VDA_Blocktext"
local unnumbered_style = "Überschrift 1 ohne Nummer"
local exported = {}          -- page ids that are part of the document
local annex_letters = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"

local function meta_string(meta, key, default)
  if meta[key] == nil then return default end
  return pandoc.utils.stringify(meta[key])
end

-- Same id as in specs_wordsource_entries.html.
local function page_id(path)
  local rel = path:sub(#root_path + 1):gsub("/$", ""):gsub("/", "-")
  return "rec-" .. rel
end

local function attr(el, name)
  return el.attributes[name] or el.attributes["data-" .. name]
end

local function fix_link(link, current_id, current_path)
  local target = link.target
  if target:match("^%a[%w+.-]*:") then return link end          -- absolute URL, mailto:
  if target:sub(1, 1) == "#" then                                 -- anchor on the same page
    link.target = "#" .. current_id .. "--" .. target:sub(2)
    return link
  end
  local path, fragment = target:match("^([^#]*)#?(.*)$")
  if path:sub(1, 1) ~= "/" then                                   -- relative to the page
    path = current_path .. path
  end
  if path:sub(1, #root_path) == root_path and exported[page_id(path)] then
    local id = page_id(path)
    link.target = "#" .. (fragment ~= "" and (id .. "--" .. fragment) or id)
  else
    link.target = site_url .. path .. (fragment ~= "" and ("#" .. fragment) or "")
  end
  return link
end

local function fix_image(img, current_path)
  local src = img.src
  if src:match("^%a[%w+.-]*:") then return img end
  if src:sub(1, 1) ~= "/" then src = current_path .. src end
  img.src = src:gsub("^/", "")                                   -- relative to --resource-path
  return img
end

local function styled(blocks, style)
  return pandoc.Div(blocks, pandoc.Attr("", {}, {["custom-style"] = style}))
end

-- Content of one page: shift headings, prefix ids, fix links and images, apply styles.
local function page_content(div)
  local level = tonumber(attr(div, "level")) or 1
  local id = attr(div, "page-id")
  local path = attr(div, "path")
  local content = pandoc.Blocks(div.content):walk({
    Header = function(h)
      h.level = math.min(h.level + level - 1, 9)
      if h.identifier ~= "" then h.identifier = id .. "--" .. h.identifier end
      return h
    end,
    Link = function(l) return fix_link(l, id, path) end,
    Image = function(i) return fix_image(i, path) end,
  })
  -- Callouts (shortcode `callout`) become notes: without icon, prefixed with "NOTE".
  content = content:walk({
    Div = function(div)
      if not div.classes:includes("ecad-callout") then return nil end
      local inlines = pandoc.Inlines({pandoc.Strong({pandoc.Str("NOTE:")}), pandoc.Space()})
      local rest = pandoc.Blocks({})
      pandoc.Blocks(div.content):walk({
        Div = function(body)
          if body.classes:includes("ecad-callout-body") then rest:extend(body.content) end
        end,
      })
      if rest[1] and (rest[1].t == "Plain" or rest[1].t == "Para") then
        inlines:extend(rest[1].content)
        rest:remove(1)
      end
      local blocks = pandoc.Blocks({pandoc.Para(inlines)})
      blocks:extend(rest)
      return blocks
    end,
  })
  -- Body text style for top-level paragraphs (lists and tables keep their own styles).
  local result = pandoc.Blocks({})
  for _, block in ipairs(content) do
    if block.t == "Para" or block.t == "Plain" then
      result:insert(styled({pandoc.Para(block.content)}, body_style))
    else
      result:insert(block)
    end
  end
  return result
end

function Pandoc(doc)
  site_url = meta_string(doc.meta, "site-url", ""):gsub("/$", "")
  root_path = meta_string(doc.meta, "root-path", "/")
  body_style = meta_string(doc.meta, "body-style", body_style)
  unnumbered_style = meta_string(doc.meta, "unnumbered-style", unnumbered_style)

  for _, block in ipairs(doc.blocks) do
    if block.t == "Div" and block.classes:includes("page-content") then
      exported[attr(block, "page-id")] = true
    end
  end

  local blocks = pandoc.Blocks({})
  local annex_count = 0
  for _, block in ipairs(doc.blocks) do
    if block.t == "Header" then
      local informative = block.classes:includes("informative")
      if block.classes:includes("annex") then
        annex_count = annex_count + 1
        local letter = annex_letters:sub(annex_count, annex_count)
        local label = "Annex " .. letter .. (informative and " (informative)" or " (normative)") .. ": "
        local inlines = pandoc.Inlines({pandoc.Str(label)})
        inlines:extend(block.content)
        blocks:insert(styled({pandoc.Para({pandoc.Span(inlines, pandoc.Attr(block.identifier))})}, unnumbered_style))
        informative = false   -- already stated in the annex title
      elseif block.classes:includes("unnumbered") then
        blocks:insert(styled({pandoc.Para({pandoc.Span(block.content, pandoc.Attr(block.identifier))})}, unnumbered_style))
      else
        block.classes = pandoc.List({})
        blocks:insert(block)
      end
      if informative then
        blocks:insert(styled({pandoc.Para({pandoc.Emph({pandoc.Str("This chapter is informative.")})})}, body_style))
      end
    elseif block.t == "Div" and block.classes:includes("page-content") then
      blocks:extend(page_content(block))
    else
      blocks:insert(block)
    end
  end

  -- Title page: edition and status below the subtitle.
  local subtitle = meta_string(doc.meta, "subtitle", "")
  local edition = meta_string(doc.meta, "edition", "")
  local status = meta_string(doc.meta, "status", "")
  local parts = {}
  for _, p in ipairs({subtitle, edition, status}) do if p ~= "" then table.insert(parts, p) end end
  doc.meta.subtitle = pandoc.MetaInlines(pandoc.Inlines(table.concat(parts, " – ")))
  if doc.meta.publishers then doc.meta.author = doc.meta.publishers end

  doc.blocks = blocks
  return doc
end
