#!/bin/bash
# Every run of the paper, in the order used: paced tissue (0D, 1D, 2D) first, spiral waves last; then the
# figures, the tables, the paper and the web report. Restartable: finished results are skipped.
#
#     bash pipelines/run_all.sh            (from the repository root)
cd "$(dirname "$0")/../sim" || exit 1
CONDS="none cisapride sotalol mexiletine chlorpromazine terfenadine"

run_until() {   # run_until <result file> <command...>: retry the command (crashes, hung browser) until the file exists
  local out=$1; shift
  for i in 1 2 3 4; do
    [ -f "$out" ] && return 0
    echo "=== $* (try $i) $(date +%H:%M)"
    "$@" || echo "exit $? for $*"
  done
  [ -f "$out" ] || echo "FAILED: $*"
}

# 1. isolated cell (0D) and cable (1D), then the paced sheet (2D), at BCL 1000 ms
for geo in 1d 2d; do
  for d in $CONDS; do
    run_until "results/tissue/${geo}_${d}_bcl1000_L24.json" python -B run_tissue.py --geometry "$geo" --drugs "$d" --bcl 1000 --headless
  done
done

# 2. 0D and 1D at BCL 500-1200 ms
for bcl in 500 600 700 800 900 1100 1200; do
  for d in $CONDS; do
    run_until "results/tissue/1d_${d}_bcl${bcl}_L24.json" python -B run_tissue.py --geometry 1d --drugs "$d" --bcl "$bcl" --headless
  done
done

# 3. spiral waves along the 13 directions of the paced sheet, only if the unperturbed spiral is single and stable
for d in $CONDS; do
  out="results/spiral_2d_${d}_24cm_v2d.json"
  [ -f "$out" ] && continue
  stable=""
  for i in 1 2 3; do
    python -B check_spiral_baseline.py "$d"; rc=$?
    [ $rc -eq 0 ] && { stable=1; break; }
    [ $rc -eq 3 ] && break                       # 3: not a single stable spiral
  done
  [ -z "$stable" ] && { echo "SKIPPED $d: unperturbed spiral is not a single stable spiral"; continue; }
  for i in $(seq 1 20); do
    [ -f "$out" ] && break
    python -B run_spiral_2d.py --drugs "$d" || echo "exit $? for spiral $d"
    sleep 10
  done
done

# 4. figures, tables, paper and web report
(cd ../paper && python -B make_figures.py && latexmk -pdf -interaction=nonstopmode main.tex > /dev/null && echo "paper/main.pdf")
python -B ../report/make_tissue_page.py ../report/index.html
