# Word Export of the VEC Recommendation (proof of concept, #1056)

The VEC Recommendation (PSI 21 / VDA 4968) is written as a section of the ECAD-WIKI
(`content/specifications/vec/recommendation`). The Word document for the official
publication process is generated from the same pages. The wiki is the single source; the
Word document is never edited for content.

```text
content/specifications/vec/recommendation/*.md
        │  hugo (output format WordSource)
        ▼
public/specifications/vec/recommendation/word-source.html   plain HTML, menu order
        │  pandoc + recommendation.lua, styles of template.docx
        ▼
chapters.docx
        │  assemble.py: chapters inserted into template.docx
        ▼
vec-recommendation-draft.docx
```

`template.docx` is the front part of the VDA / PSI recommendation document, derived with
`make-template.py`: title page (logos, layout), Disclaimer, Copyright, Contents, List of
figures, and the section that defines page header and footer. Version, status and date of
title page and footer are placeholders, filled from the `document` front matter of the
section's `_index.md`. Contents and List of figures are Word fields; Word updates them when
the document is opened.

## Content Structure

```text
recommendation/
  _index.md              landing page in the wiki (not exported); `document`: version,
                         status, date for title page and footer
  scope.md               chapter (h1), headings in the page (##) become sub chapters
  publication-set.md
  terms.md
  background.md          normative: false → "This chapter is informative."
  use-cases/_index.md    chapter with sub pages
  use-cases/uc1-….md     sub chapter (h2), ## inside the page become h3
  principles/…
  requirements/…
  model-overview.md
  conformance.md
  annex-mapping.md       annex: true → "Annex A (informative): …"
```

Conventions:

- **Order** = the menu `vec-recommendation` (weights), the same as the sidebar and the
  printable version. File and directory names are stable slugs without chapter numbers, so
  that URLs do not change when chapters are reordered.
- **Heading levels**: the menu depth of a page gives the level of its title (chapter = 1).
  Inside a page, `##` is the first level below the page title.
- **Numbers** are not written in the text. Word numbers the headings with the numbering of
  the VDA heading styles; the wiki shows the structure in the sidebar.
- **Front matter**: `numbered: false`, `annex: true`, `normative: false`,
  `wordExport: false` (page only in the wiki).
- **Disclaimer and Copyright** are part of the template (text of the publishers), not of the
  wiki section.
- **Links**: links between pages of the recommendation become internal links in Word, all
  other links (model documentation, guidelines, `vec-class`) become absolute links to
  `https://ecad-wiki.prostep.org`.
- **Shortcodes** are rendered by Hugo as for the wiki. `callout` becomes a NOTE paragraph.
  Use only shortcodes that produce plain HTML (no scripts, no interactive elements).

## Files

| File | Purpose |
|---|---|
| `layouts/specs/list.wordsource.html`, `layouts/_partials/specs_wordsource_entries.html` | WordSource output format: the complete section as plain HTML |
| `layouts/_markup/render-link.wordsource.html` | Link hook of the WordSource format (forces Hugo to render the content for this format) |
| `recommendation.lua` | pandoc filter: heading levels, ids, links, images, VDA styles, annexes, informative chapters |
| `template.docx` | Front part, styles, numbering, page header and footer of the VDA document |
| `make-template.py` | Derives `template.docx` from a VDA / PSI recommendation document |
| `assemble.py` | Inserts the chapters into the template (relationships, images, list numbering, ids, table style, placeholders) |
| `build-docx.sh` | Runs pandoc (local installation or container `pandoc/core`) and `assemble.py` |

## Usage

```sh
# Build the wiki into a separate directory, then generate the document
hugo -d /tmp/site
tools/recommendation-docx/build-docx.sh /tmp/site /tmp/vec-recommendation-draft.docx

# Update the template from a new VDA / PSI recommendation document
python3 tools/recommendation-docx/make-template.py <recommendation.docx> tools/recommendation-docx/template.docx
```

Generated documents on GitHub:

| Trigger | Where to download |
|---|---|
| Pull request changing the recommendation | Workflow run "VEC Recommendation (Word)" of the PR → artifact `vec-recommendation-docx` (90 days) |
| Tag `recommendation/*` | Pre-release of the tag (permanent) |
| Merge to `main` | ECAD-WIKI: `specifications/vec/recommendation/vec-recommendation-draft.docx` |

## Publication Process

1. **Working draft**: the changes for an edition are made on a branch with a pull request
   (issues, reviews, history). Every push builds the Word document of the PR.
2. **Draft for comments**: the working group freezes a state with a git tag on the branch
   (e.g. `recommendation/ed4-draft1`); the Word document of the tag's release is submitted
   to prostep ivip / VDA for the comment phase.
3. **Comments** are resolved in the wiki pages (pull requests referencing the comments), not
   in the Word document. A new draft is generated from the next tag.
4. **Publication**: the final tag is the published edition; then the pull request is merged. The editorial work of the
   publishers (layout, cover, final PDF) happens on the generated document. Editorial changes
   to the wording are transferred back to the wiki pages, so that the next edition starts
   from the published text.
5. **After publication** the wiki section continues as the working draft of the next
   edition; the landing page links the published edition (PDF).

## Known Limitations of the Proof of Concept

- Sub chapters of annexes are numbered like main chapters (the template has no annex
  numbering); annexes without sub chapters work.
- Figure captions and the list of figures are not yet mapped to the VDA `caption` style.
- Lists use the pandoc list styles, not the VDA list styles (`Aufzählung …`).
- The template is derived from the 3rd edition layout; a new VDA template is taken over
  with `make-template.py` (it expects the paragraphs "Version …" / "Status: …" on the title
  page and "… / V … / <date>" in the footers).
