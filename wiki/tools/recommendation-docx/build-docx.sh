#!/usr/bin/env bash
# Generates the Word document of the VEC Recommendation from the built ECAD-WIKI.
#
# Usage: build-docx.sh <site-dir> <output.docx>
#   site-dir     output directory of the Hugo build (e.g. public/), containing
#                specifications/vec/recommendation/word-source.html
#   output.docx  the generated document
#
# Environment:
#   SITE_URL      base URL for links into the wiki (default: https://ecad-wiki.prostep.org)
#   SECTION       section to export (default: specifications/vec/recommendation)
#   PANDOC_IMAGE  container image if pandoc is not installed (default: pandoc/core:3.6)
set -euo pipefail

tool_dir=$(cd "$(dirname "$0")" && pwd)
site_dir=$(cd "$1" && pwd)
out_dir=$(mkdir -p "$(dirname "$2")" && cd "$(dirname "$2")" && pwd)
out_name=$(basename "$2")
section=${SECTION:-specifications/vec/recommendation}
site_url=${SITE_URL:-https://ecad-wiki.prostep.org}
image=${PANDOC_IMAGE:-pandoc/core:3.6}
source_html="$site_dir/$section/word-source.html"

if [ ! -f "$source_html" ]; then
  echo "error: $source_html not found (is the WordSource output enabled for the section?)" >&2
  exit 1
fi

# Metadata of title page and footer (see `document` in the section's _index.md)
meta() {
  grep -oE "<meta name=\"?$1\"? content=(\"[^\"]*\"|[^ >]*)" "$source_html" \
    | head -1 | sed -E 's/.*content=//; s/^"//; s/"$//' || true
}
version=$(meta version); status=$(meta status); date=$(meta date)

# pandoc writes the chapters into a temporary document, styled with the template
work=$(mktemp -d); trap 'rm -rf "$work"' EXIT
if command -v pandoc >/dev/null 2>&1; then
  run=(pandoc); tool=$tool_dir; tmp=$work; cd "$site_dir"
else
  run=(docker run --rm -u "$(id -u):$(id -g)"
       -v "$site_dir:/site:ro" -v "$tool_dir:/tool:ro" -v "$work:/work" -w /site "$image")
  tool=/tool; tmp=/work
fi

"${run[@]}" "$section/word-source.html" --from html --to docx \
  --reference-doc "$tool/template.docx" \
  --lua-filter "$tool/recommendation.lua" \
  --resource-path . \
  -M site-url="$site_url" -M root-path="/$section/" \
  -o "$tmp/chapters.docx"

# Title page, Disclaimer, Copyright, Contents, header and footer come from the template
python3 "$tool_dir/assemble.py" "$tool_dir/template.docx" "$work/chapters.docx" "$out_dir/$out_name" \
  "version=$version" "status=$status" "date=$date"
echo "written: $out_dir/$out_name (version $version, $status, $date)"
