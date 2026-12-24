#!/bin/bash
# usage: run_dock.sh <target> <budget_seconds> <exhaustiveness> <ligdir> <outfile>
set -u
S=/home/claude/structures
T=$1; BUDGET=$2; EX=$3; LIGDIR=$4; OUT=$5
read NAME PDB CX CY CZ SX SY SZ < <(grep "^$T " $S/boxes.txt)
touch "$OUT"
START=$(date +%s)
DEADLINE=$((START + BUDGET))
dock_one () {
  [ "$(date +%s)" -ge "$DEADLINE" ] && return 0
  local L=$1 ID SC
  ID=$(basename "$L" .pdbqt)
  SC=$(/home/claude/bin/vina --receptor "$S/${T}.pdbqt" --ligand "$L" \
      --center_x $CX --center_y $CY --center_z $CZ \
      --size_x $SX --size_y $SY --size_z $SZ \
      --exhaustiveness $EX --cpu 1 --num_modes 1 --seed 42 --out /dev/null 2>/dev/null \
      | awk '$1=="1"{print $2; exit}')
  [ -n "$SC" ] && printf '%s\t%s\n' "$ID" "$SC" >> "$OUT"
  return 0
}
export -f dock_one; export S T CX CY CZ SX SY SZ EX OUT DEADLINE
cut -f1 "$OUT" 2>/dev/null | sort -u > /tmp/done_$T.txt
for L in $LIGDIR/*.pdbqt; do
  ID=$(basename "$L" .pdbqt)
  grep -qx "$ID" /tmp/done_$T.txt && continue
  echo "$L"
done | xargs -P 2 -I{} bash -c 'dock_one "$@"' _ {}
TOT=$(ls $LIGDIR/*.pdbqt | wc -l)
echo "$T ex=$EX: $(cut -f1 $OUT | sort -u | wc -l)/$TOT done, this run $(( $(date +%s) - START ))s"
