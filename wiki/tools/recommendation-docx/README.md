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
        │  pandoc + recommendation.lua + reference.docx (VDA template)
        ▼
vec-recommendation-draft.docx   (+ postprocess.py: heading numbering, table style)
```

## Content Structure

```text
recommendation/
  _index.md              landing page in the wiki (not exported); metadata of the title page
  disclaimer.md          numbered: false
  copyright.md           numbered: false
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
| `reference.docx` | Styles, page setup, header and footer of the VDA template |
| `make-reference.py` | Derives `reference.docx` from a VDA recommendation document |
| `postprocess.py` | Restores the heading numbering of the template, applies the VDA table style |
| `build-docx.sh` | Runs pandoc (local installation or container `pandoc/core`) and the post-processing |

## Usage

```sh
# Build the wiki into a separate directory, then generate the document
hugo -d /tmp/site
tools/recommendation-docx/build-docx.sh /tmp/site /tmp/vec-recommendation-draft.docx

# Update the reference document from a new VDA template
python3 tools/recommendation-docx/make-reference.py <template.docx> tools/recommendation-docx/reference.docx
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
- The title page uses the `Title` / `Subtitle` styles of the template, not the VDA cover.
