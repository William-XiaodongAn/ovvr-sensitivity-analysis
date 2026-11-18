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
# Stop if Overleaf has edits made since the last sync: they would be overwritten. Bring them into paper/ first,
# or run with FORCE=1 to overwrite them on purpose.
last=$(git log --format=%H --grep='^Sync from tnnp-tissue-identifiability' -n 1)
if [ -n "$last" ] && [ "${FORCE:-0}" != 1 ]; then
    edits=$(git log --format=%H "$last"..HEAD --invert-grep --grep='^Sync from tnnp-tissue-identifiability' -- .)   # commits that change files
    if [ -n "$edits" ]; then
        echo "Overleaf has edits since the last sync (not overwritten; bring them into paper/ or rerun with FORCE=1):"
        git log --format='  %h %an %ad %s' --date=format:'%m-%d %H:%M' --stat "$last"..HEAD \
            --invert-grep --grep='^Sync from tnnp-tissue-identifiability'
        exit 1
    fi
fi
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
