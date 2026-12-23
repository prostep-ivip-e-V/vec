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

if [ ! -f "$site_dir/$section/word-source.html" ]; then
  echo "error: $site_dir/$section/word-source.html not found" \
       "(is the WordSource output enabled for the section?)" >&2
  exit 1
fi

# pandoc runs in the site directory, so that image paths resolve against the built site.
if command -v pandoc >/dev/null 2>&1; then
  run=(pandoc); tool=$tool_dir; out=$out_dir; cd "$site_dir"
else
  run=(docker run --rm -u "$(id -u):$(id -g)"
       -v "$site_dir:/site:ro" -v "$tool_dir:/tool:ro" -v "$out_dir:/out" -w /site "$image")
  tool=/tool; out=/out
fi

"${run[@]}" "$section/word-source.html" --from html --to docx \
  --reference-doc "$tool/reference.docx" \
  --lua-filter "$tool/recommendation.lua" \
  --resource-path . \
  --toc --toc-depth 3 -M toc-title=Contents \
  -M site-url="$site_url" -M root-path="/$section/" \
  -o "$out/$out_name"

python3 "$tool_dir/postprocess.py" "$out_dir/$out_name" "$tool_dir/reference.docx"
echo "written: $out_dir/$out_name"
