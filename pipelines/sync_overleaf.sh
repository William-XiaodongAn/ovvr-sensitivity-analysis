#!/usr/bin/env bash
# Copy the paper (main.tex, refs.bib, figures, tables) into a local clone of the Overleaf project and push it.
#
#   bash pipelines/sync_overleaf.sh [Overleaf clone, default ../overleaf-paper]
#
# The repository is the source: files in the clone are overwritten. Pull edits made on Overleaf into paper/ first.
set -euo pipefail
HERE=$(cd "$(dirname "$0")/.." && pwd)
OL=${1:-$HERE/../overleaf-paper}

cd "$OL"
git pull -q
cp "$HERE/paper/main.tex" "$HERE/paper/refs.bib" "$HERE/paper/make_figures.py" .
[ -f "$HERE/paper/main.pdf" ] && cp "$HERE/paper/main.pdf" .      # the local build, so no stale PDF is left
mkdir -p figures tables
rm -f tables/*.tex figures/*.pdf                                   # mirror the repository: tables and figures removed there go here too
cp "$HERE"/paper/figures/*.pdf figures/
cp "$HERE"/paper/tables/*.tex tables/

git add -A
if git diff --cached --quiet; then
    echo "Overleaf is up to date"
    exit 0
fi
git commit -q -m "Sync from tnnp-tissue-identifiability $(git -C "$HERE" rev-parse --short HEAD)"
git push -q
echo "pushed to Overleaf:"
git show --stat --format= HEAD
