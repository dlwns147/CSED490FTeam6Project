#!/bin/bash
# rloop adapter (2026-12-02): the template engine runs Codex as `codex exec --sandbox read-only -C {workdir}`, but on GS11 Codex's sandbox
# (bwrap) cannot start, so Codex could not read any bundle file (verified: "filesystem sandbox failed to start"). This wrapper keeps Codex
# file-less: it concatenates the engine's bundle (text files only, size-capped) into a stdin pack, aborts if any Pi access value appears
# (fixed-string check against the untracked pi.env), and runs Codex in an empty directory with --json + --output-last-message so the
# engine's codex_jsonl parser works unchanged.   usage (rloop.json agents.codex.read_cmd): codex_ro.sh {workdir} {outfile} {instruction}
set -e; trap 'rm -rf "$E" "$PK"' EXIT
W=$1; OUT=$2; INS=$3; shift 3; MARGS=("$@");  # per-job model / effort args from rloop/models.py ({model_args})
 P=$(cd "$(dirname "$0")/../.." && pwd); E=$(mktemp -d); PK=$(mktemp)
{ echo "# Bundle (your working directory, concatenated; you cannot run commands or open files — everything you may read is below)"
  (cd "$W" && find . -type f -size -400k | sort | while read -r f; do
     # text files only: grep -I skips binaries (`file` is not installed on GS11)
     if grep -Iq . "$f" || [ ! -s "$f" ]; then echo; echo "=== $f"; cat "$f"; fi; done)
} > "$PK"
. $P/pi.env; for v in "$PI_HOST" "$PI_USER@" "$(basename "$PI_KEY")"; do
  if [ -n "$v" ] && grep -qF -- "$v" "$PK"; then echo "secret value in the Codex bundle; aborting" >&2; rm -rf "$E" "$PK"; exit 2; fi; done
set +e; timeout 3600 "${CODEX_BIN:-$(command -v codex || echo /root/.nvm/versions/node/v24.21.0/bin/codex)}" exec "${MARGS[@]}" --json --sandbox read-only --skip-git-repo-check -C "$E" --output-last-message "$OUT" \
  "$INS

(Adapter note: the files referred to above are provided on stdin as '=== ./path' sections; do not try to run commands.)" < "$PK"
rc=$?; rm -rf "$E" "$PK"; exit $rc
