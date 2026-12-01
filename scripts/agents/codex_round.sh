#!/bin/bash
# Two-agent research loop (2026-12-01): run Codex as an independent, READ-ONLY researcher / reviewer. Claude is the only agent that writes code
# or runs experiments. Codex's own sandbox cannot execute commands on GS11 (bwrap: no user namespaces), and running it unsandboxed would let it
# read SSH keys, so Codex gets NO file access at all: the evidence is a mechanically built pack (scripts/agents/make_pack.py) piped on stdin.
#   scripts/agents/codex_round.sh <pack: blind|audit> <prompt-file> <output-name> [audit-since-date]
# blind = per-arm raw-result aggregates + job lines, no write-ups (independent gap finding)
# audit = the same + QUEUE.md entries since a date + PI_RESULTS.md (verdict audits)
# review = the same + the comma-separated project files given as the 4th argument (cross-reviews)
set -e
A=/SSD/dl_imp_vla/agents; P=/NAS/SJ/POSTECH/dl_imp/project; PACK=$1; PROMPT=$2; OUT=$3; SINCE=${4:-2026-11-30}
[ "$PACK" = blind ] || [ "$PACK" = audit ] || [ "$PACK" = review ] || { echo "pack must be blind, audit or review"; exit 1; }
/SSD/dl_imp_vla/env/bin/python $P/scripts/agents/make_pack.py $PACK $A/pack_$OUT.md $SINCE
# secret guard: the actual Pi host / user / key name from the untracked pi.env (never hard-coded here), searched as fixed strings
. $P/pi.env; for v in "$PI_HOST" "$PI_USER@" "$(basename "$PI_KEY")"; do
  if grep -qF -- "$v" $A/pack_$OUT.md $PROMPT; then echo "secret value found in the Codex input; aborting"; exit 2; fi
done
mkdir -p $A/empty
timeout 3600 /root/.nvm/versions/node/v24.21.0/bin/codex --search exec -s read-only -C $A/empty --skip-git-repo-check -o $P/docs/agents/$OUT.md "$(cat $PROMPT)" < $A/pack_$OUT.md > $A/last_codex_run_$OUT.log 2>&1
echo "codex wrote $P/docs/agents/$OUT.md ($(wc -c < $P/docs/agents/$OUT.md) bytes)"
