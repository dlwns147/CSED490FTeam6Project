#!/bin/bash
# Two-agent research loop (2026-12-01): run Codex as an independent, READ-ONLY researcher / reviewer. Claude is the only agent that writes code
# or runs experiments. Codex never sees the working project directory (it holds untracked Pi access files): it reads a fresh git clone of the
# tracked files plus a copy of the result JSONs. Its answer is written verbatim to docs/agents/.
#   scripts/agents/codex_round.sh <view: repo|blind> <prompt-file> <output-name>
# view repo  = tracked files incl. docs (for audits / reviews of written claims)
# view blind = code + raw results only, no docs / README (for independent gap finding)
set -e
A=/SSD/dl_imp_vla/agents; P=/NAS/SJ/POSTECH/dl_imp/project; VIEW=$1; PROMPT=$2; OUT=$3
# refresh the sanitized views: tracked files only, then the result JSONs (no chain scripts / logs, which name the Pi host)
git -C $A/repo pull -q; cd /SSD/dl_imp_vla/rt
for d in $(ls -d g2[5-9][0-9] g3[0-9][0-9] 2>/dev/null); do mkdir -p $A/results/$d; cp -u $d/*.json $A/results/$d/ 2>/dev/null || true; done
rm -rf $A/blind; mkdir -p $A/blind; (cd $A/repo && tar --exclude=./docs --exclude=./README.md --exclude=./results.html --exclude=./presentation --exclude=./.git -cf - .) | (cd $A/blind && tar xf -)
ln -sfn $A/results $A/blind/results; ln -sfn $A/results $A/repo/results_data
# secret guard: the actual Pi host / user / key path from the untracked pi.env (never hard-coded here), searched as fixed strings
. $P/pi.env; for v in "$PI_HOST" "$PI_USER@" "$(basename "$PI_KEY")"; do
  if grep -rIlqF -- "$v" $A/repo $A/blind $A/results 2>/dev/null; then echo "secret value found in the Codex views; aborting"; exit 2; fi
done
DIR=$A/$VIEW; [ "$VIEW" = repo ] || [ "$VIEW" = blind ] || { echo "view must be repo or blind"; exit 1; }
timeout 3600 codex exec -s read-only -C $DIR --skip-git-repo-check -o $P/docs/agents/$OUT.md "$(cat $PROMPT)" > $A/last_codex_run.log 2>&1
echo "codex wrote $P/docs/agents/$OUT.md ($(wc -c < $P/docs/agents/$OUT.md) bytes)"
