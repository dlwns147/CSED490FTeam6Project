#!/bin/bash
# gs09-dlimp cleanup (hourly.py runs it from the project root). DRY=1 only lists what would be deleted, with sizes.
# Scope: caches (__pycache__) and smoke output (smoke* dirs/logs/.end, smN.jobs) under /SSD/dl_imp_vla/work/E-00NN,
# only for experiments closed in knowledge/outcomes.jsonl, report.md status done/failed/infeasible, no open run, no
# live call. Kept: E-0038 / E-0039 (raw output cited), anything a report.md "Cleanup" section, an audit*.md or an
# outcomes.jsonl "cleanup" field says is kept / cited / left on purpose, *.py code. Every delete goes through
# scripts/unused.py. Anything else (other work/ entries, other folders) is untouched; unknown origin is only listed.
set -u
ROOT=$(pwd)
WORK=/SSD/dl_imp_vla/work
DRY=${DRY:-0}
KEEP_EXP="E-0038 E-0039"
freed() { du -sh "$1" 2>/dev/null | cut -f1; }
gone() { python3 "$ROOT/scripts/unused.py" "$@" && rm -rf -- "$@"; }

python3 - "$WORK" "$KEEP_EXP" > /tmp/.site_cleanup_cand.$$ <<'PY'
import glob, json, os, re, sys
work, keep_exp = sys.argv[1], sys.argv[2].split()
def lines(f):
    try:
        for ln in open(f):
            try:
                yield json.loads(ln)
            except ValueError:
                pass
    except OSError:
        return
outc = {}
for o in lines("knowledge/outcomes.jsonl"):
    outc[o.get("exp")] = str(o.get("cleanup", ""))
live = set()
if os.path.exists("process/calls_running.txt"):
    for ln in open("process/calls_running.txt"):
        p = ln.split()
        pid, _, host = (p[0] if p else "").partition("@")
        if len(p) < 2 or not pid.isdigit():
            continue
        if host and host != os.uname().nodename.split(".")[0]:
            live |= set(re.findall(r"E-\d+", ln)); continue
        try:
            os.kill(int(pid), 0); live |= set(re.findall(r"E-\d+", ln))
        except OSError:
            pass
KEPT = re.compile(r"kept|keep|cited|left on purpose|needed|not delete", re.I)
for e in sorted(outc):
    d = f"experiments/{e}/"
    if not e or e in keep_exp or e in live or not os.path.isdir(d) or not os.path.isdir(f"{work}/{e}"):
        continue
    # jobs.jsonl of closed experiments keeps unclosed rows (stale 'running' / setup); open runs naming a path are
    # still honoured per path by scripts/unused.py, so they do not block the whole experiment here.
    try:
        st = re.search(r"^status:\s*(\S+)", open(d + "report.md").read(), re.M).group(1)
    except (OSError, AttributeError):
        continue
    if st not in ("done", "failed", "infeasible"):
        continue
    # text that may say "kept": report.md Cleanup sections, audit*.md, outcomes cleanup field
    txt = [outc[e]]
    rep = open(d + "report.md").read()
    for m in re.finditer(r"^#+ *Cleanup.*?(?=^#|\Z)", rep, re.M | re.S):
        txt.append(m.group(0))
    for a in glob.glob(d + "audit*.md"):
        txt.append(open(a).read())
    sent = [s for t in txt for s in re.split(r"(?<=[.;])\s+|\n", t) if KEPT.search(s)]
    def cited(path):
        rel = os.path.relpath(path, f"{work}/{e}")
        names = {rel, os.path.basename(path)}
        return any(n in s for n in names for s in sent)
    for root, dirs, files in os.walk(f"{work}/{e}"):
        for n in list(dirs):
            full = os.path.join(root, n)
            if n == "__pycache__" or n.lower().startswith("smoke"):
                dirs.remove(n)
                print(("KEEP-CITED " if cited(full) else "") + full)
        for n in files:
            full = os.path.join(root, n)
            low = n.lower()
            if n.endswith(".py"):
                continue
            if "smoke" in low or re.fullmatch(r"sm\d*\.jobs|sm\d*\.log", low):
                print(("KEEP-CITED " if cited(full) else "") + full)
PY
n=0
while IFS= read -r line; do
  case "$line" in
    KEEP-CITED\ *) echo "kept (cited/kept in report): ${line#KEEP-CITED }"; continue ;;
  esac
  [ -e "$line" ] || continue
  s=$(freed "$line")
  if [ "$DRY" = 1 ]; then echo "would delete $line $s"
  elif gone "$line"; then echo "deleted $line $s"; n=$((n + 1)); fi
done < /tmp/.site_cleanup_cand.$$
rm -f /tmp/.site_cleanup_cand.$$
echo "work cleanup: $n entries removed (DRY=$DRY; in-use ones kept)"
exit 0
