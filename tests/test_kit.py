"""Tests of the process kit's helper scripts (no engine)."""
import hashlib
import json
import os
import subprocess
import sys
import time
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import packet  # noqa: E402
import score  # noqa: E402

PRE = ("# x\n- Units per arm: {n}\n\n```predictions\n"
       "- {{role: win, metric: acc, group: ours, vs: base, direction: above, threshold: 0.05}}\n"
       "- {{role: kill, metric: acc, group: ours, vs: base, direction: below, threshold: 0.0}}\n```\n")


def _exp(tmp_path, ours, base, n=3, split=False):
    ed = tmp_path / "E-0001"
    (ed / "results").mkdir(parents=True)
    (ed / "prereg.md").write_text(PRE.format(n=n))
    rows = [{"metric": "acc", "group": g, "unit": f"u{i}", "value": v, **({"split": "eval"} if split else {})}
            for g, vals in (("ours", ours), ("base", base)) for i, v in enumerate(vals)]
    if split:
        rows.append({"metric": "acc", "group": "ours", "unit": "fit0", "value": -9, "split": "fit"})
    (ed / "results" / "per_unit.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    (ed / "prereg.lock").write_text(hashlib.sha256((ed / "prereg.md").read_bytes()).hexdigest() + "  prereg.md\n")
    return ed


def test_score_promote_kill_hold(tmp_path):
    assert score.score(_exp(tmp_path / "a", [0.9, 0.8, 0.85], [0.5, 0.5, 0.6]))["verdict"] == "promote"
    assert score.score(_exp(tmp_path / "b", [0.4, 0.4, 0.4], [0.5, 0.5, 0.5]))["verdict"] == "kill"
    assert score.score(_exp(tmp_path / "c", [0.52, 0.51, 0.5], [0.5, 0.5, 0.5]))["verdict"] == "hold"
    r = score.score(_exp(tmp_path / "d", [0.9, 0.9], [0.5, 0.5]))  # 2 units < Units per arm 3
    assert r["verdict"] == "hold" and r["units_short"] == {"acc/ours": 2, "acc/base": 2}
    r = score.score(_exp(tmp_path / "e", [0.9, 0.8, 0.85], [0.5, 0.5, 0.6], split=True))  # fit units left out
    assert r["verdict"] == "promote" and r["checks"][0]["n"]["ours"] == 3 and r["checks"][0]["ci95"]


def test_score_problems_never_decisive(tmp_path):
    """Duplicate units, a missing lock or an edited prereg turn a promote into `invalid`; unpaired arms still score."""
    ed = _exp(tmp_path / "a", [0.9, 0.8, 0.85], [0.5, 0.5, 0.6])
    with open(ed / "results" / "per_unit.jsonl", "a") as f:
        f.write(json.dumps({"metric": "acc", "group": "ours", "unit": "u0", "value": 0.9}) + "\n")
    r = score.score(ed)
    assert r["verdict"] == "invalid" and any("duplicate" in p for p in r["problems"])
    ed = _exp(tmp_path / "b", [0.9, 0.8, 0.85], [0.5, 0.5, 0.6])
    (ed / "prereg.lock").unlink()
    assert score.score(ed)["verdict"] == "invalid"
    ed = _exp(tmp_path / "c", [0.9, 0.8, 0.85], [0.5, 0.5, 0.6])
    rows = [json.loads(x) for x in (ed / "results" / "per_unit.jsonl").read_text().splitlines()]
    for r_ in rows:
        if r_["group"] == "base":
            r_["unit"] = "b" + r_["unit"]
    (ed / "results" / "per_unit.jsonl").write_text("".join(json.dumps(x) + "\n" for x in rows))
    r = score.score(ed)
    assert r["verdict"] == "promote" and r["checks"][0]["paired"] is False and r["checks"][0]["ci95"]


def test_score_cli_lock(tmp_path):
    ed = _exp(tmp_path, [0.9, 0.8, 0.85], [0.5, 0.5, 0.6])
    out = subprocess.run([sys.executable, str(ROOT / "scripts" / "score.py"), str(ed), "--out", str(ed / "v.json")],
                         capture_output=True, text=True, check=True)
    assert json.loads(out.stdout)["lock_ok"] is True and (ed / "v.json").exists()
    (ed / "prereg.md").write_text((ed / "prereg.md").read_text() + "\nedited\n")
    assert score.main([str(ed)]) == 0


def test_packet_allowlist(tmp_path):
    root = tmp_path / "proj"
    ed = root / "experiments" / "E-0001"
    (ed / "results").mkdir(parents=True)
    (ed / "prereg.md").write_text("p")
    (ed / "report.md").write_text("executor says promote")
    (ed / "results" / "per_unit.jsonl").write_text("{}\n")
    (ed / "results" / "model.safetensors").write_text("w")
    (tmp_path / "secret.md").write_text("PI notes")
    os.symlink(tmp_path / "secret.md", ed / "results" / "link.md")
    got = packet.build(tmp_path / "pk", ["experiments/E-0001"], root, packet.DEFAULT_EXCLUDE)
    assert "experiments/E-0001/prereg.md" in got and "experiments/E-0001/results/per_unit.jsonl" in got
    assert not any(g.endswith(("report.md", "safetensors", "link.md")) for g in got)
    with pytest.raises(SystemExit):
        packet.build(tmp_path / "pk2", ["../secret.md"], root, packet.DEFAULT_EXCLUDE)
    with pytest.raises(SystemExit):
        packet.build(tmp_path / "pk", ["experiments"], root, packet.DEFAULT_EXCLUDE)  # exists


def test_issue_flow_standalone(tmp_path):
    import issue as I
    remote = tmp_path / "remote.git"
    subprocess.run(["git", "init", "-q", "--bare", str(remote)], check=True)
    I.setup(tmp_path, {"project": "qt", "role": "project", "remote": str(remote), "cache": str(tmp_path / "c1")})
    iid = I.report("kit problem", "evidence")["number"]
    assert I.waiting() == []
    I.setup(tmp_path, {"project": "tpl", "role": "template", "remote": str(remote), "cache": str(tmp_path / "c2")})
    assert [i["number"] for i in I.waiting()] == [iid]
    I.fixed(iid, "abc", "adopt it")
    I.setup(tmp_path, {"project": "qt", "role": "project", "remote": str(remote), "cache": str(tmp_path / "c1")})
    assert [i["number"] for i in I.waiting()] == [iid]
    I.done(iid, "adopted")
    assert I.show(iid)["state"] == "closed"


def test_session_start_hook(tmp_path):
    root = tmp_path / "proj"
    (root / "process").mkdir(parents=True)
    (root / "experiments" / "E-0001").mkdir(parents=True)
    (root / "CLAUDE.md").write_text("RULES-HERE\n")
    (root / "RESEARCH.md").write_text("# R\n## Now\n- Running: E-0001 full\n## Standing\n- old\n")
    (root / "process" / "directives.md").write_text("## Active\n- D-001 small models first\n## Retired\n- D-000 old\n")
    (root / "experiments" / "E-0001" / "jobs.jsonl").write_text(
        json.dumps({"run_id": "E-0001-s0", "where": "slurm:7", "status": "running"}) + "\n"
        + json.dumps({"run_id": "E-0001-s1", "status": "done", "rc": 0}) + "\n")
    (root / "decisions.jsonl").write_text(json.dumps({"id": "Q1", "what": "ask user", "status": "open"}) + "\n")
    out = subprocess.run(["bash", str(ROOT / "hooks" / "session-start.sh"), str(root), "--with-rules"],
                         capture_output=True, text=True).stdout
    assert "RULES-HERE" in out and "E-0001 full" in out and "small models first" in out and "D-000" not in out
    assert "E-0001-s0" in out and "E-0001-s1" not in out and "Q1 ask user" in out and "- old" not in out


def test_issue_redaction(tmp_path):
    import socket
    import issue as I
    I.setup(tmp_path, {})
    t = I.redact(f"run on {socket.gethostname()} at 10.1.2.3 in {Path.home()}/SJ/x")
    assert socket.gethostname() not in t and "10.1.2.3" not in t and str(Path.home()) not in t and "~/SJ/x" in t
    I.setup(tmp_path, {"redact": False})
    assert "10.1.2.3" in I.redact("10.1.2.3")


def test_history_renders_records_and_idea_board(tmp_path):
    import history
    root = tmp_path / "proj"
    ed = root / "experiments" / "E-0001"
    (ed / "results").mkdir(parents=True)
    (ed / "prereg.md").write_text("# Prefix probe\n- Estimand: gain of a second attempt\n- Code change: new\n")
    (ed / "prereg.lock").write_text("x")
    (ed / "report.md").write_text("status: running\n")
    (ed / "jobs.jsonl").write_text(json.dumps({"run_id": "r1", "status": "running"}) + "\n")
    (root / "knowledge").mkdir()
    (root / "knowledge" / "claims.jsonl").write_text(
        json.dumps({"id": "C-1", "kind": "hypothesis", "title": "untested idea", "status": "hypothesized"}) + "\n"
        + json.dumps({"id": "C-2", "kind": "hypothesis", "title": "tested idea", "status": "refuted",
                      "evidence": [{"type": "experiment", "ref": "E-0000"}]}) + "\n")
    (root / "knowledge" / "graveyard.jsonl").write_text(json.dumps({"id": "G-1", "summary": "s", "revive_if": "cheap probe exists"}) + "\n")
    (root / "archive" / "engine").mkdir(parents=True)
    (root / "archive" / "engine" / "HISTORY.md").write_text("old")
    text = history.render(root)
    assert "Prefix probe" in text and "1 running" in text and "archive/engine/HISTORY.md" in text
    board = text.split("## Idea board")[1].split("## Claims")[0]
    assert "C-1" in board and "C-2" not in board and "cheap probe exists" in board


def test_history_gate_record(tmp_path):
    """The batch table counts the value gate's verdicts and classes and the claims adopted from that batch; theses are
    listed; ungated idea-board claims say so."""
    import history
    root = tmp_path / "proj"
    b = root / "scouts" / "261206-1000-abcd"
    b.mkdir(parents=True)
    (b / "codex.md").write_text("```gaps\ngaps:\n- title: a\n  source_type: bridge\n- title: b\n  source_type: lit-lit\n```\n")
    (b / "roles.txt").write_text("codex=internal claude=external\n")
    (b / "gate_codex.md").write_text("```gate\ngate:\n- {id: K1, verdict: PASS, class: strong}\n"
                                     "- {id: K2, verdict: REJECT, class: incremental, pattern: knob}\n"
                                     "- {id: K3, verdict: MERGE, class: incremental, parent: C-1}\n```\n")
    (b / "gate_claude.md").write_text("```gate\ngate:\n- {id: K1, verdict: PASS, class: moderate}\n"
                                      "- {id: K2, verdict: PARK, class: moderate}\n"
                                      "- {id: K3, verdict: REJECT, class: superficial}\n```\n")
    (root / "process").mkdir()
    (root / "process" / "theses.md").write_text("# Theses\n\n## T-1 · why flips happen · active\n- Question: q\n")
    (root / "knowledge").mkdir()
    (root / "knowledge" / "claims.jsonl").write_text(
        json.dumps({"id": "C-1", "kind": "hypothesis", "title": "old", "status": "hypothesized"}) + "\n"
        + json.dumps({"id": "C-9", "kind": "hypothesis", "title": "new", "status": "hypothesized", "thesis": "T-1",
                      "value_class": "strong", "gate": "scouts/261206-1000-abcd K1 PASS"}) + "\n")
    text = history.render(root)
    row = [l for l in text.splitlines() if l.startswith("| 261206-1000-abcd")][0]
    assert "codex=internal" in row and "gate_codex.md): 1 / 1 / 0 / 1" in row and "gate_claude.md): 1 / 0 / 1 / 1" in row
    assert "strong 1" in row and "incremental 2" in row and "split 1" in row and "C-9" in row
    assert "(bridge 1, lit-lit 1)" in row
    assert "T-1 · why flips happen" in text and "6 gate verdicts, 2 PASS, 1 candidates the two gates split on, 1 adopted" in text
    board = text.split("## Idea board")[1].split("## Claims")[0]
    assert "not gated" in board and "| strong |" in board

def test_job_end_line_and_index(tmp_path):
    """A job's own end line closes its launch line (last line per run_id); the hook flags a running line of a closed
    experiment; history.py writes experiments/index.md and reads legacy closed.json."""
    import history
    root = tmp_path / "proj"
    for e in ("E-0001", "E-0002"):
        (root / "experiments" / e).mkdir(parents=True)
        (root / "experiments" / e / "prereg.md").write_text(f"# t{e}\n- Estimand: q{e}\n")
    (root / "experiments" / "E-0001" / "jobs.jsonl").write_text(
        json.dumps({"run_id": "a", "status": "running", "gpus": 2}) + "\n"
        + json.dumps({"run_id": "a", "status": "done", "rc": 0, "start": 0, "end": 3600}) + "\n"
        + json.dumps({"run_id": "b", "status": "running"}) + "\n")
    (root / "experiments" / "E-0002" / "closed.json").write_text(json.dumps({"outcome": "kill"}))
    (root / "knowledge").mkdir()
    (root / "knowledge" / "outcomes.jsonl").write_text(json.dumps({"exp": "E-0001", "outcome": "hold"}) + "\n")
    out = subprocess.run(["bash", str(ROOT / "hooks" / "session-start.sh"), str(root)], capture_output=True, text=True).stdout
    assert " a " not in out and "E-0001 b" in out and "CLOSED" in out
    e = history.experiment(root / "experiments" / "E-0001")
    assert e["gpu_h"] == 2.0 and e["running"] == 1
    history.main(["--root", str(root)])
    idx = (root / "experiments" / "index.md").read_text()
    assert "E-0001 · hold" in idx and "E-0002 · kill" in idx and "qE-0002" in idx


def test_score_overlap_and_declared_pairing(tmp_path):
    ed = _exp(tmp_path, [0.9, 0.8, 0.85], [0.5, 0.5, 0.6])
    pre = (ed / "prereg.md").read_text().replace("direction: below, threshold: 0.0", "direction: below, threshold: 0.5")
    (ed / "prereg.md").write_text(pre + "- Pairing: paired\n")
    (ed / "prereg.lock").write_text(hashlib.sha256((ed / "prereg.md").read_bytes()).hexdigest() + "\n")
    r = score.score(ed)
    assert any("overlap" in p for p in r["problems"]) and r["verdict"] in ("invalid", "hold")


def test_hook_decisions_by_id_and_unknown_jobs(tmp_path):
    root = tmp_path / "p"
    (root / "experiments" / "E-0001").mkdir(parents=True)
    (root / "decisions.jsonl").write_text(json.dumps({"id": "Q-1", "what": "ask", "status": "open"}) + "\n"
                                          + json.dumps({"id": "Q-1", "status": "closed"}) + "\n"
                                          + json.dumps({"id": "Q-2", "what": "still open"}) + "\n")
    (root / "experiments" / "E-0001" / "jobs.jsonl").write_text(json.dumps({"run_id": "u", "status": "unknown"}) + "\n")
    out = subprocess.run(["bash", str(ROOT / "hooks" / "session-start.sh"), str(root)], capture_output=True, text=True).stdout
    assert "Q-1" not in out and "Q-2 still open" in out and "E-0001 u" in out


def test_standing_rules_in_every_prompt():
    """The proposal rule is in every proposing prompt and the review rule in every reviewing prompt, word for word as in
    PROCESS.md; the PI's CLAUDE.md template names both."""
    import re
    norm = lambda t: re.sub(r"\s+", " ", t)
    proc = norm((ROOT / "PROCESS.md").read_text())
    rules = re.findall(r"\*\*(Proposal|Review|Analysis) rule\.\*\*(.*?)(?=\*\*|$)", proc.split("## Roles and models")[0])
    text = {k: v.strip() for k, v in rules}
    assert set(text) == {"Proposal", "Review", "Analysis"}
    need = {"scout.md": ["Proposal"], "scout_stage2.md": ["Proposal"], "value_gate.md": ["Proposal", "Review"],
            "reviewer.md": ["Proposal", "Review", "Analysis"], "auditor.md": ["Review", "Analysis"],
            "cross_review.md": ["Proposal", "Review", "Analysis"], "executor.md": ["Analysis"],
            "prereg_author.md": ["Proposal", "Analysis"]}
    for f, ks in need.items():
        body = norm((ROOT / "prompts" / f).read_text())
        for k in ks:
            assert text[k] in body, (f, k)
    claude = norm((ROOT / "templates" / "CLAUDE.md").read_text())
    assert "incremental or superficial" in claude and "more seeds" in claude and "average alone" in claude


def test_score_breakdown_by_level(tmp_path):
    """A promote on the average is also reported per level of each `by` factor (no decision from it)."""
    ed = tmp_path / "E-0001"
    (ed / "results").mkdir(parents=True)
    (ed / "prereg.md").write_text(PRE.format(n=4))
    rows = []
    for i, (t, o, b) in enumerate([("a", 1, 0), ("a", 1, 0), ("b", 0, 1), ("b", 1, 1)]):
        rows += [{"metric": "acc", "group": "ours", "unit": f"u{i}", "value": o, "by": {"task": t}},
                 {"metric": "acc", "group": "base", "unit": f"u{i}", "value": b, "by": {"task": t}}]
    (ed / "results" / "per_unit.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
    (ed / "prereg.lock").write_text(hashlib.sha256((ed / "prereg.md").read_bytes()).hexdigest() + "  prereg.md\n")
    r = score.score(ed)
    by = r["checks"][0]["by"]["task"]
    assert r["verdict"] == "promote" and by["a"]["value"] == 1.0 and by["b"]["value"] == -0.5
    assert by["a"]["n"] == {"ours": 2, "base": 2}


def test_packet_blind_redacts_verdicts(tmp_path):
    root = tmp_path / "p"
    (root / "results" / "logs").mkdir(parents=True)
    (root / "results" / "logs" / "run.log").write_text('{"verdict": "kill", "acc": 0.5}\ncomputed_verdict: promote\nkill rows ok\n')
    out = tmp_path / "pk"
    copied = packet.build(out, ["results"], root, packet.DEFAULT_EXCLUDE, [packet.VERDICT_RE])
    text = (out / "results" / "logs" / "run.log").read_text()
    assert "kill\"" not in text and "promote" not in text and "kill rows ok" in text and '"acc": 0.5' in text
    assert any("redacted" in c for c in copied)


def test_literature_add_and_slice(tmp_path, monkeypatch):
    """literature.py files a searches block (searches appended, refs and map rows upserted by id) and slices the map by
    area terms, newest first, with the earlier searches on them."""
    import literature, types
    monkeypatch.setattr(literature, "LIT", tmp_path / "lit")
    ans = tmp_path / "a.md"
    ans.write_text("text\n```searches\nsearches:\n- {query: \"kv cache key error\", where: arXiv, hits: [\"arXiv:2601.00001 T\"], open: \"sign\"}\n"
                   "refs:\n- {id: \"arXiv:2601.00001\", title: \"T\", url: u, checked: \"2026-12-06\"}\n"
                   "papers:\n- {id: \"arXiv:2601.00001\", title: \"KV cache paper\", result: r1, open: o1}\n"
                   "- {id: \"arXiv:2609.00002\", title: \"MoE routing\", result: r2}\n```\n")
    literature.add(types.SimpleNamespace(answer=str(ans), batch="scouts/b1", by="codex"))
    ans.write_text("```searches\npapers:\n- {id: \"arXiv:2601.00001\", endpoint: e1}\n```\n")
    literature.add(types.SimpleNamespace(answer=str(ans), batch="scouts/b2", by="claude"))
    rows = [json.loads(l) for l in (tmp_path / "lit" / "map.jsonl").read_text().splitlines()]
    r = [x for x in rows if x["id"] == "arXiv:2601.00001"][0]
    assert len(rows) == 2 and r["result"] == "r1" and r["endpoint"] == "e1" and r["added"]
    out = tmp_path / "pk" / "literature.md"
    literature.slice_(types.SimpleNamespace(areas="kv cache; nothing", out=str(out), max=40))
    t = out.read_text()
    assert "arXiv:2601.00001 (2026-01)" in t and "MoE" not in t and "kv cache key error -> sign" in t


def test_hook_stays_under_limit_with_state_first(tmp_path):
    """A hook output over ~10 KB reaches the model only as a 2 KB preview: the state comes first and the whole output
    stays under the limit; long rules are replaced by a pointer."""
    root = tmp_path / "p"
    (root / "process").mkdir(parents=True)
    (root / "CLAUDE.md").write_text("R" * 6000 + "\n")
    (root / "RESEARCH.md").write_text("## Now\n- Method in use: M\n" + "- line\n" * 900 + "## Standing\n")
    (root / "process" / "directives.md").write_text(
        "## Active\n" + "".join(f"- D-{i:03d} · words {i}\n  PI reading: long\n" for i in range(300)) + "## Retired\n")
    out = subprocess.run(["bash", str(ROOT / "hooks" / "session-start.sh"), str(root), "--with-rules"],
                         capture_output=True, text=True).stdout
    assert len(out) <= 9000 and out.startswith("# Resume") and "Method in use: M" in out
    assert "D-299" in out and "D-000" not in out and "PI reading" not in out and "read" in out.split("Project rules")[1]


def _watch_proj(tmp_path):
    root = tmp_path / "w"
    (root / "process").mkdir(parents=True)
    (root / "experiments" / "E-0001").mkdir(parents=True)
    return root


def _watch(root, *args):
    return subprocess.run([sys.executable, str(ROOT / "scripts" / "watch.py"), *args], cwd=root, capture_output=True,
                          text=True, timeout=60).stdout


def test_watch_wakes_on_ended_call_and_lost_run(tmp_path):
    root = _watch_proj(tmp_path)
    p = subprocess.Popen(["true"]); p.wait()
    (root / "process" / "calls_running.txt").write_text(f"{p.pid} E-0001/exec_1 out.jsonl\n")
    (root / "experiments" / "E-0001" / "jobs.jsonl").write_text(
        json.dumps({"run_id": "r1", "where": "local", "pid": p.pid, "status": "running"}) + "\n")
    out = _watch(root, "--max", "5")
    assert "WAKE" in out and "E-0001/exec_1" in out and "ended" in out and "r1" in out
    out = _watch(root, "--max", "2", "--poll", "1", "--ok", "exec_1", "--ok", "r1")
    assert "hourly check" in out


def test_watch_stall_and_idle(tmp_path):
    root = _watch_proj(tmp_path)
    sleeper = subprocess.Popen(["sleep", "30"])
    try:
        out_f = root / "s.jsonl"; out_f.write_text("x")
        old = os.path.getmtime(out_f) - 3600; os.utime(out_f, (old, old))
        (root / "process" / "calls_running.txt").write_text(f"{sleeper.pid} E-0001/exec_2 {out_f}\n")
        out = _watch(root, "--max", "5")
        assert "stalled" in out and "exec_2" in out
        (root / "process" / "calls_running.txt").write_text("")
        (root / "kit.json").write_text(json.dumps({"watch": {"idle_min": 0}}))
        (root / "process" / "site_status.sh").write_text("echo 'idle host:4 (no job)'\n")
        out = _watch(root, "--max", "10", "--poll", "1")
        assert "idle host:4" in out and "fill it" in out
        out = _watch(root, "--max", "2", "--poll", "1", "--ok", "idle host:4")
        assert "hourly check" in out
    finally:
        sleeper.kill()


def test_kit_sh_cresult_reads_stream_json(tmp_path):
    s = tmp_path / "exec_1.jsonl"
    s.write_text(json.dumps({"type": "system"}) + "\n" + json.dumps({"type": "result", "result": "status: running", "is_error": False}) + "\n")
    bad = tmp_path / "bad.jsonl"
    bad.write_text(json.dumps({"type": "result", "result": "", "is_error": True, "subtype": "error_max_budget_usd"}) + "\n")
    sh = f"cd {tmp_path} && source {ROOT}/scripts/kit.sh && cresult {s} {tmp_path}/o.md && ! cresult {bad} {tmp_path}/b.md && cat {tmp_path}/o.md"
    r = subprocess.run(["bash", "-c", sh], capture_output=True, text=True)
    assert r.returncode == 0 and "status: running" in r.stdout


def test_user_level_hook_finds_the_project(tmp_path):
    proj = tmp_path / "parent" / "host" / "proj"
    (proj / "hooks").mkdir(parents=True)
    (proj / "experiments" / "E-0001" / "calls" / "audit_1").mkdir(parents=True)
    (proj / "CHARTER.md").write_text("c\n")
    (proj / "CLAUDE.md").write_text("PROJECT-RULES\n")
    (proj / "RESEARCH.md").write_text("## Now\n- NOW-LINE\n")
    import shutil
    shutil.copy(ROOT / "hooks" / "session-start.sh", proj / "hooks" / "session-start.sh")

    def run(cwd, env=None):
        return subprocess.run(["bash", str(ROOT / "hooks" / "kit-hook.sh")], input=json.dumps({"cwd": str(cwd)}),
                              capture_output=True, text=True,
                              env={**os.environ, "KIT_SSH_DIR": str(tmp_path / "nossh"), "KIT_WAKE_DIR": str(tmp_path / "wake"),
                                   **(env or {})}).stdout
    assert "NOW-LINE" in run(proj) and "PROJECT-RULES" not in run(proj)
    assert (tmp_path / "wake" / "roots.txt").read_text().splitlines() == [f"{proj}\t{proj}"]   # registered once
    out = run(tmp_path / "parent")
    assert "NOW-LINE" in out and "PROJECT-RULES" in out
    assert run(proj / "experiments" / "E-0001" / "calls" / "audit_1") == ""      # packets stay blind
    assert run(proj, {"KIT_NO_HOOK": "1"}) == ""
    side = tmp_path / "parent" / "code"; side.mkdir()
    (side / ".kit-root").write_text("../host/proj\n")
    assert "NOW-LINE" in run(side) and "PROJECT-RULES" in run(side)                # pointer to a sibling root
    (proj / ".claude").mkdir()
    (proj / ".claude" / "settings.json").write_text('{"hooks": "bash /old/machine/proj/hooks/session-start.sh"}')
    assert "NOW-LINE" in run(proj)                       # a stale path from another machine does not silence the hook
    (proj / ".claude" / "settings.json").write_text(f'{{"hooks": "bash {proj}/hooks/session-start.sh"}}')
    assert run(proj) == ""                                                        # no double output
    (proj / ".claude" / "settings.json").write_text((ROOT / "templates" / "claude_settings.json").read_text())
    assert run(proj) == ""                                 # the shipped project hook ($CLAUDE_PROJECT_DIR) counts too
    cmd = json.loads((ROOT / "templates" / "claude_settings.json").read_text())["hooks"]["SessionStart"][0]["hooks"][0]["command"]
    out = subprocess.run(["bash", "-c", cmd], env={**os.environ, "CLAUDE_PROJECT_DIR": str(proj)},
                         capture_output=True, text=True).stdout
    assert "NOW-LINE" in out                               # and it prints the Resume from the project's own copy
    s = tmp_path / "settings.json"
    s.write_text(json.dumps({"model": "m", "hooks": {"SessionStart": [{"hooks": [{"type": "command", "command": "other"}]}]}}))
    for _ in range(2):
        subprocess.run([sys.executable, str(ROOT / "scripts" / "install_hook.py"), "--settings", str(s), "--no-cron"], check=True,
                       capture_output=True)
    d = json.loads(s.read_text())
    cmds = [h["command"] for g in d["hooks"]["SessionStart"] for h in g["hooks"]]
    assert d["model"] == "m" and "other" in cmds and sum("kit-hook.sh" in c for c in cmds) == 1


def test_kit_sh_ex_registers_the_calls_own_pid(tmp_path):
    """issue 261207-2056: the registered pid must be the call's own process, alive while it runs."""
    (tmp_path / "experiments" / "E-0001" / "calls").mkdir(parents=True)
    fake = tmp_path / "fakeclaude"; fake.write_text("#!/bin/bash\nsleep 3\necho '{\"type\":\"result\",\"result\":\"ok\"}'\n")
    fake.chmod(0o755)
    sh = f"cd {tmp_path} && source {ROOT}/scripts/kit.sh && CLAUDE={fake} && ex E-0001 1 sonnet 1 >/dev/null"
    subprocess.run(["bash", "-c", sh], check=True, timeout=30)
    pid = (tmp_path / "process" / "calls_running.txt").read_text().split()[0].split("@")[0]
    assert os.path.exists(f"/proc/{pid}")
    assert "fakeclaude" in open(f"/proc/{pid}/cmdline").read() or "sleep" in open(f"/proc/{pid}/cmdline").read()


def test_literature_accepts_yaml_fence_and_fails_loudly(tmp_path, monkeypatch):
    import literature
    monkeypatch.setattr(literature, "LIT", tmp_path / "lit")
    ans = tmp_path / "a.md"
    ans.write_text("x\n```yaml\nsearches:\n- {query: q1, where: w, hits: [], open: o}\npapers:\n- {id: 'arXiv:2601.00001', title: T}\n```\n")
    literature.add(type("A", (), {"answer": str(ans), "batch": "b", "by": "codex"})())
    assert "arXiv:2601.00001" in (tmp_path / "lit" / "map.jsonl").read_text()
    ans.write_text("no block\n```python\nprint(1)\n```\n")
    with pytest.raises(SystemExit):
        literature.add(type("A", (), {"answer": str(ans), "batch": "b", "by": "codex"})())


def test_watch_issue_311c(tmp_path):
    """--ok matches the printed message; plain json receipts are never 'stalled'; runs of an experiment whose
    executor is alive are left to it."""
    root = _watch_proj(tmp_path)
    sleeper = subprocess.Popen(["sleep", "30"])
    try:
        rec = root / "exec_1.json"; rec.write_text("")
        old = os.path.getmtime(rec) - 3600; os.utime(rec, (old, old))
        p = subprocess.Popen(["true"]); p.wait()
        (root / "process" / "calls_running.txt").write_text(f"{sleeper.pid} E-0001/exec_1 {rec}\n")
        (root / "experiments" / "E-0001" / "jobs.jsonl").write_text(
            json.dumps({"run_id": "E-0001-r1", "where": "local", "pid": p.pid, "status": "running"}) + "\n")
        (root / "process" / "site_status.sh").write_text("echo 'end E-0001-r2 EXIT 0'\n")
        assert "hourly check" in _watch(root, "--max", "2", "--poll", "1")
        (root / "process" / "calls_running.txt").write_text("")
        out = _watch(root, "--max", "2", "--poll", "1")
        assert "E-0001-r1" in out and "E-0001-r2" in out
        msg = [ln for ln in out.splitlines() if "E-0001-r1" in ln][0].split(" ", 2)[2]
        assert "hourly check" in _watch(root, "--max", "2", "--poll", "1", "--ok", msg[:40], "--ok", "E-0001-r2")
    finally:
        sleeper.kill()


def test_slots_gate(tmp_path):
    """slots.py counts only real model calls, reports its limits, and lets a call start when the machine is free."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import slots
    assert slots.is_call(["/x/claude", "-p", "hi"]) and slots.is_call(["/x/codex", "exec", "--json"])
    assert not slots.is_call(["bash", "-c", "claude -p"]) and not slots.is_call(["/x/claude"])
    assert not slots.is_call(["/x/codex", "app-server"])
    env = {**os.environ, "RLOOP_MAX_CALLS": "50", "RLOOP_MAX_CALLS_PROJECT": "50", "RLOOP_MAX_LOAD": "100"}
    out = subprocess.run([sys.executable, str(ROOT / "scripts" / "slots.py"), "status"], cwd=tmp_path, env=env,
                         capture_output=True, text=True).stdout
    assert "limits 50 / 50" in out
    r = subprocess.run([sys.executable, str(ROOT / "scripts" / "slots.py"), "wait"], cwd=tmp_path, env=env, timeout=20)
    assert r.returncode == 0


def test_watch_helpers_and_strays(tmp_path, monkeypatch):
    """`bg` helpers of a closed experiment are ended; an old process of the project no record owns is reported."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import watch
    monkeypatch.chdir(tmp_path)
    (tmp_path / "process").mkdir()
    h = subprocess.Popen(["sleep", "60"], start_new_session=True)
    d = subprocess.Popen(["sleep", "61"], start_new_session=True)
    (tmp_path / "process" / "helpers.txt").write_text(f"{h.pid} E-0001 w 0 log\n{d.pid} E-0002 w 0 log\n")
    live = watch.helpers({"E-0001"}, {})
    assert h.wait(timeout=5) is not None and live == {d.pid}
    assert "E-0001/w" in watch.REAPED[-1] and str(h.pid) not in (tmp_path / "process" / "helpers.txt").read_text()
    s = subprocess.Popen(["bash", "-c", "sleep 30; true", str(tmp_path / "x")], cwd=tmp_path)
    try:
        assert s.pid in watch.strays(set(), min_h=0)
        assert s.pid not in watch.strays({s.pid}, min_h=0)
        m = subprocess.Popen(["bash", "-c", "exec -a 'ssh: /x/cm/abc [mux]' sleep 30"], cwd=tmp_path)
        time.sleep(0.3)
        assert m.pid not in watch.strays(set(), min_h=0)
        m.kill()
    finally:
        s.kill(); d.kill()


def test_ssh_reuse_added_once(tmp_path):
    """install_hook.py --ssh-only adds the ControlMaster block to ~/.ssh/config and *.conf host files, once."""
    d = tmp_path / ".ssh"; d.mkdir()
    (d / "config").write_text("Host a\n  HostName a.example\n")
    (d / "site.conf").write_text("Host b\n  ProxyJump a\n")
    (d / "own.conf").write_text("Host c\n  ControlMaster no\n")
    (d / "notes.conf").write_text("nothing here\n")
    for _ in range(2):
        subprocess.run([sys.executable, str(ROOT / "scripts" / "install_hook.py"), "--ssh-only", "--quiet",
                        "--ssh-dir", str(d)], check=True)
    for f in ("config", "site.conf"):
        assert (d / f).read_text().count("ControlPersist 30m") == 1
    assert "ControlPersist" not in (d / "own.conf").read_text() + (d / "notes.conf").read_text()
    assert (d / "cm").is_dir()
    assert "Host * !github.com" in (d / "config").read_text()


def test_ssh_reuse_old_block_migrated(tmp_path):
    """An old block that multiplexed GitHub too is rewritten to leave git hosts out."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import install_hook as ih
    d = tmp_path / ".ssh"; d.mkdir()
    (d / "config").write_text("Host a\n" + ih.OLD_BLOCK)
    ih.ssh_reuse(d, quiet=True)
    t = (d / "config").read_text()
    assert ih.BLOCK in t and t.count("ControlPersist") == 1


def test_watch_ssh_job_id_is_not_slurm(tmp_path, monkeypatch):
    """A job_id on an ssh run (a remote pid) is never looked up in the Slurm queue (issue 261208-0005)."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import watch
    monkeypatch.chdir(tmp_path)
    (tmp_path / "experiments" / "E-0001").mkdir(parents=True)
    (tmp_path / "experiments" / "E-0001" / "jobs.jsonl").write_text(
        json.dumps({"run_id": "r1", "event": "pid", "job_id": 160155, "where": "ssh:gs14:gpu5", "status": "running"}) + "\n")
    asked = []
    monkeypatch.setattr(watch, "squeue", lambda ids: asked.append(ids) or {})
    c = watch.snapshot(watch.CFG)
    assert not any("left the queue" in m for m in c.values()) and asked in ([], [[]])


def test_watch_reconcile_writes_end_lines(tmp_path, monkeypatch):
    """--reconcile appends end lines from log stamps for gone local runs and runs with an EXIT stamp; leaves live ones."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import watch
    monkeypatch.chdir(tmp_path)
    d = tmp_path / "experiments" / "E-0001"; d.mkdir(parents=True)
    (d / "a.log").write_text("START 1000 host GPUS=0\nwork\nEXIT 0 4600\n")
    (d / "b.log").write_text("START 1000 host\n")
    os.utime(d / "b.log", (time.time() - 3600, time.time() - 3600))     # a fresh log would keep the run open
    gone = subprocess.Popen(["true"]); gone.wait()
    live = subprocess.Popen(["sleep", "30"])
    try:
        rows = [{"run_id": "a", "where": "local", "pid": gone.pid, "gpus": 2, "log": str(d / "a.log"), "status": "running"},
                {"run_id": "b", "where": "local", "pid": gone.pid, "log": str(d / "b.log"), "status": "running"},
                {"run_id": "c", "where": "local", "pid": live.pid, "log": str(d / "b.log"), "status": "running"}]
        (d / "jobs.jsonl").write_text("".join(json.dumps(r) + "\n" for r in rows))
        watch.reconcile()
        last = {x["run_id"]: x for x in map(json.loads, (d / "jobs.jsonl").read_text().splitlines())}
        assert last["a"]["status"] == "done" and last["a"]["gpu_h"] == 2.0 and last["a"]["event"] == "end"
        assert last["b"]["status"] == "unknown" and last["c"]["status"] == "running"
        assert len((d / "jobs.jsonl").read_text().splitlines()) == 5
    finally:
        live.kill()


def test_site_cleanup_keeps_paused_experiments(tmp_path):
    """Only closed AND finished experiments (no open run, no live call) are removable; paused ones stay."""
    import json, subprocess
    src = (ROOT / "templates/site_cleanup.example.sh").read_text()
    script = src.replace("exit 0\n", 'echo "REMOVABLE: $removable"\nexit 0\n')
    (tmp_path / "knowledge").mkdir()
    (tmp_path / "process").mkdir()
    out = [{"exp": e} for e in ("E-0001", "E-0002", "E-0003", "E-0004")]
    (tmp_path / "knowledge/outcomes.jsonl").write_text("".join(json.dumps(o) + "\n" for o in out))
    def exp(e, status, runs):
        d = tmp_path / "experiments" / e
        d.mkdir(parents=True)
        (d / "report.md").write_text(f"status: {status}\n\n# Report {e}\n")
        (d / "jobs.jsonl").write_text("".join(json.dumps(r) + "\n" for r in runs))
    exp("E-0001", "done", [{"run_id": "r1", "status": "running"}, {"run_id": "r1", "status": "ok"}])
    exp("E-0002", "running", [{"run_id": "r1", "status": "running"}, {"run_id": "r1", "status": "stopped", "paused": True}])
    exp("E-0003", "done", [{"run_id": "r1", "status": "running"}])
    exp("E-0004", "failed", [])
    (tmp_path / "process/calls_running.txt").write_text(f"{os.getpid()} exec_E-0004_2 x.jsonl\n")
    exp("E-0005", "done", [])                                   # not closed
    r = subprocess.run(["bash", "-c", script], cwd=tmp_path, capture_output=True, text=True)
    assert r.returncode == 0, r.stderr
    line = [l for l in r.stdout.splitlines() if l.startswith("REMOVABLE")][0]
    assert line.split()[1:] == ["E-0001"]


def test_executor_background_refused():
    """hooks/no-background.py denies background Bash and monitors in executor calls; plain Bash passes."""
    import json, subprocess
    h = str(ROOT / "hooks/no-background.py")
    def run(d):
        return subprocess.run([sys.executable, h], input=json.dumps(d), capture_output=True, text=True).stdout
    out = run({"tool_name": "Bash", "tool_input": {"command": "sleep 1", "run_in_background": True}})
    assert json.loads(out)["hookSpecificOutput"]["permissionDecision"] == "deny"
    assert "deny" in run({"tool_name": "Monitor", "tool_input": {}})
    assert run({"tool_name": "Bash", "tool_input": {"command": "ls"}}) == ""
    kit = (ROOT / "scripts/kit.sh").read_text()
    assert "no-background.py" in kit and '--settings "{\\"hooks\\"' in kit


def test_site_block_new_site_and_memory_in_resume(tmp_path):
    """A project moves between machines: the Resume shows this machine's block of process/sites.md (or NEW SITE with
    the values found here) and the project's portable memory."""
    root = tmp_path / "p"
    (root / "process").mkdir(parents=True)
    (root / "CHARTER.md").write_text("# c\n")
    (root / "RESEARCH.md").write_text("## Now\n- next: run E-0003\n")
    (root / "process" / "memory.md").write_text("# m\n<!-- x -->\n- (12-08) lesson: never write checkpoints to the NAS.\n")
    env = {**os.environ, "KIT_SITE": "box-a"}
    hook = lambda: subprocess.run(["bash", str(ROOT / "hooks" / "session-start.sh"), str(root)], env=env,
                                  capture_output=True, text=True).stdout
    out = hook()
    assert "NEW SITE box-a" in out and "never write checkpoints to the NAS" in out and "run E-0003" in out
    (root / "process" / "sites.md").write_text(
        "# Sites\n\n## box-b\n- Claude binary: /nope\n\n## box-a  ctr123\n- Project root: /x\n- Claude binary: /bin/true\n")
    out = hook()
    assert "Site box-a" in out and "/bin/true" in out and "box-b" not in out and "NEW SITE" not in out
    def get(k, e, *more):
        env = {**os.environ, "KIT_SITE": e, "HOME": str(tmp_path), "PATH": "/usr/bin:/bin"}
        return subprocess.run([sys.executable, str(ROOT / "scripts/sites.py"), "get", k, *more], cwd=root, env=env,
                              capture_output=True, text=True).stdout.strip()
    assert get("Claude", "ctr123", "binary") == "/bin/true"     # an extra name of the block matches
    assert get("Project", "box-a", "root") == "/x"
    assert get("Claude", "box-b", "binary") == ""               # not executable here and none found: empty, never /nope
    # site notes: only this site's section; probe: the block's Probe, else site_status.<first name>.sh
    (root / "process" / "site_notes.md").write_text("# notes\n## box-b\n- scratch /b\n## box-a\n- scratch /a\n")
    (root / "process" / "site_status.box-a.sh").write_text("echo hi\n")
    run = lambda *a: subprocess.run([sys.executable, str(ROOT / "scripts/sites.py"), *a], cwd=root,
                                    env={**os.environ, "KIT_SITE": "ctr123"}, capture_output=True, text=True).stdout
    assert "/a" in run("notes") and "/b" not in run("notes")
    assert run("probe").strip() == "process/site_status.box-a.sh"
    # a legacy CLAUDE.md Site section whose Project root is another checkout -> NEW SITE
    (root / "process" / "sites.md").unlink()
    (root / "CLAUDE.md").write_text("## Site and dispatch\n- Project root: /elsewhere/proj\n- Claude binary: /bin/true\n")
    assert "NEW SITE" in hook()
    (root / "CLAUDE.md").write_text(f"## Site and dispatch\n- Project root: {root}\n- Claude binary: /bin/true\n")
    assert "NEW SITE" not in hook() and "/bin/true" in hook()


def test_watch_ignores_pids_of_another_machine(tmp_path):
    """After a move, calls and runs of the old machine are not judged ended here (their pids mean nothing here)."""
    root = _watch_proj(tmp_path)
    (root / "process" / "calls_running.txt").write_text("999999@other-box E-0001/exec_1 out.jsonl\n")
    (root / "experiments" / "E-0001" / "jobs.jsonl").write_text(
        json.dumps({"run_id": "r1", "where": "local", "pid": 999999, "host": "other-box", "status": "running"}) + "\n")
    out = _watch(root, "--now")
    assert "runs on other-box" in out and "ended" not in out and "is gone" not in out
    out = _watch(root, "--max", "3")                             # present at the start: wakes at once, not at the hour
    assert "WAKE" in out and "runs on other-box" in out and "hourly" not in out
    for f in ("templates/sites.md", "templates/memory.md", "templates/gitignore"):
        assert (ROOT / f).exists()
    assert "process/calls_running.txt" in (ROOT / "templates/gitignore").read_text()


def test_resume_shows_goal_and_user_directions(tmp_path):
    root = tmp_path / "p"; root.mkdir()
    (root / "CHARTER.md").write_text("# C\n## 1. Goal\nBeat X at equal memory.\n## 2a. Directions the user added\n"
                                     "<!-- note -->\n- 2026-12-08: \"also consider studying KV eviction\"\n## 3. Baselines\n- b\n")
    out = subprocess.run(["bash", str(ROOT / "hooks" / "session-start.sh"), str(root)], capture_output=True, text=True).stdout
    assert "Beat X at equal memory" in out and "KV eviction" in out and "<!--" not in out


def test_score_single_aggregate_row_is_a_problem(tmp_path):
    """12-09: 'Units per arm: 1' aggregate rows gave a degenerate interval [v, v] that passed as decisive."""
    ed = _exp(tmp_path / "a", [0.9], [0.5], n=1)
    r = score.score(ed)
    assert r["checks"][0]["ci95"] is None and r["verdict"] == "invalid"
    assert any("aggregate row" in p for p in r["problems"])
    r = score.score(_exp(tmp_path / "b", [0.7, 0.7, 0.7], [0.5, 0.4, 0.6]))
    assert any("same value" in n for n in r["notes"])


def test_history_claims_index_and_spend(tmp_path):
    import history
    (tmp_path / "knowledge").mkdir()
    (tmp_path / "knowledge" / "claims.jsonl").write_text(json.dumps({"id": "C-1", "status": "hypothesized", "thesis": "T-1",
                                                                     "estimand": "gap between A and B"}) + "\n")
    (tmp_path / "knowledge" / "graveyard.jsonl").write_text(json.dumps({"id": "G-1", "idea": "old idea", "revive_if": "x"}) + "\n")
    c = tmp_path / "experiments" / "E-0001" / "calls"; c.mkdir(parents=True)
    (c / "exec_1.jsonl").write_text(json.dumps({"type": "result", "total_cost_usd": 2.5}) + "\n")
    s = tmp_path / "scouts" / "b1"; s.mkdir(parents=True)
    (s / "codex.jsonl").write_text(json.dumps({"type": "turn.completed", "usage": {"input_tokens": 1_000_000,
                                   "cached_input_tokens": 400_000, "output_tokens": 0}}) + "\n")
    assert history.main(["--root", str(tmp_path)]) == 0
    idx = (tmp_path / "knowledge" / "claims_index.md").read_text()
    assert "C-1 · hypothesized · T-1 · gap between A and B" in idx and "G-1 · graveyard" in idx
    sp = history.spend(tmp_path)
    assert "executor $2.5" in sp and "0.6M fresh + 0.4M cached" in sp and "scout 100%" in sp
    assert json.loads((tmp_path / "process" / "spend.jsonl").read_text().splitlines()[-1])["claude_usd"]["executor"] == 2.5
    import cost
    assert abs(cost.price("claude-opus-5-5", {"input_tokens": 1e6, "output_tokens": 1e6, "cache_read_input_tokens": 1e6,
                                              "cache_creation_input_tokens": 1e6}) - (4 + 20 + 0.2 + 8)) < 1e-9
    for f in ("prompts/launch_check.md",):
        assert "ok_to_launch" in (ROOT / f).read_text()
    proc = (ROOT / "PROCESS.md").read_text()
    assert "claims_index.md" in proc and "launch_check.md" in proc and "HISTORY.md\n" not in proc.split("gate_codex CHARTER.md")[1][:80]


def test_watch_alive_treats_zombie_as_ended():
    import importlib.util, subprocess, time, os
    spec = importlib.util.spec_from_file_location("w", os.path.join(os.path.dirname(__file__), "..", "scripts", "watch.py"))
    w = importlib.util.module_from_spec(spec); spec.loader.exec_module(w)
    p = subprocess.Popen(["true"])
    for _ in range(50):
        if open(f"/proc/{p.pid}/stat").read().split(") ")[1][0] == "Z":
            break
        time.sleep(0.05)
    assert not w.alive(str(p.pid))      # exited, not yet reaped
    assert w.alive(str(os.getpid()))
    p.wait()
    assert not w.alive(str(p.pid))


def test_watch_lanes_without_probe(tmp_path):
    import subprocess, sys, os
    script = os.path.join(os.path.dirname(__file__), "..", "scripts", "watch.py")
    r = subprocess.run([sys.executable, script, "--lanes"], cwd=tmp_path, capture_output=True, text=True)
    assert r.returncode == 1 and "NO GPU PROBE" in r.stdout
    (tmp_path / "process").mkdir()
    (tmp_path / "process" / "site_status.sh").write_text("echo 'idle h:3 (no job)'\n")
    r = subprocess.run([sys.executable, script, "--lanes"], cwd=tmp_path, capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout.startswith("idle h:3") and "1 idle lane" in r.stdout


def _kit_project(tmp_path):
    import shutil, os
    kit = os.path.join(os.path.dirname(__file__), "..")
    for d in ("scripts", "prompts"):
        shutil.copytree(os.path.join(kit, d), tmp_path / d, ignore=shutil.ignore_patterns("__pycache__"))
    (tmp_path / "process").mkdir()
    (tmp_path / "process" / "observations.md").write_text("- obs 1\n")
    (tmp_path / "CHARTER.md").write_text("# charter\n")
    (tmp_path / "scouts").mkdir()
    return tmp_path


def test_scout_batch_stops_on_empty_slice(tmp_path):
    import subprocess
    p = _kit_project(tmp_path)
    import datetime as _dt
    (p / "process").mkdir(exist_ok=True)
    (p / "process/frontier.md").write_text(f"Refreshed: {_dt.date.today()}\n| 1 | best | x | y | z | limit |\n")
    r = subprocess.run(["bash", "scripts/scout_batch.sh", "scouts/b1", "nothing here"], cwd=p, capture_output=True, text=True)
    assert r.returncode == 3, r.stderr
    assert "0 papers" in (p / "scouts/b1/batch.done").read_text()
    assert "batch/b1" in (p / "process/calls_running.txt").read_text()


def test_scout_batch_runs_both_seats_with_stub_calls(tmp_path):
    import subprocess, json
    p = _kit_project(tmp_path)
    (p / "knowledge/literature").mkdir(parents=True)
    (p / "knowledge/literature/map.jsonl").write_text(json.dumps(
        {"id": "2401.00001", "title": "rotation area paper", "areas": ["rotation"], "month": "2026-11",
         "result": "r", "assumption": "a", "endpoint": "e", "open": "o", "contradicts": ""}) + "\n")
    stub = ('slot() { :; }\n'
            'cx() { printf "```gaps\\ngaps:\\n- {title: a, question: q}\\n```\\n" > "$2"; echo "{\\"thread_id\\": \\"t\\"}" > "$3"; }\n'
            'cxm() { cx "$@"; }\n'
            'cxr() { cp "$(dirname "$4")/codex_1.md" "$2"; : > "$3"; }\n'
            'cxmr() { cxr "$@"; }\n'
            'codex() { echo "real codex called in a test" >&2; return 1; }\n'   # 12-13: an unstubbed cxmr spent real calls
            'cl() { printf "```gaps\\ngaps: []\\n```\\n" > "$2"; : > "$3"; }\n'
            'clr() { : ; }\n')
    with open(p / "scripts/kit.sh", "a") as f:
        f.write("\n" + stub)
    r = subprocess.run(["bash", "scripts/scout_batch.sh", "scouts/b3", "rotation"], cwd=p, capture_output=True, text=True)
    assert r.returncode == 4 and "frontier" in (p / "scouts/b3/batch.done").read_text()   # frontier first
    import datetime as _dt
    (p / "process/frontier.md").write_text(f"# Frontier\nRefreshed: {_dt.date.today()}\n| 1 | best | x | y | z | limit |\n")
    r = subprocess.run(["bash", "scripts/scout_batch.sh", "scouts/b2", "rotation"], cwd=p, capture_output=True, text=True)
    done = (p / "scouts/b2/batch.done").read_text()
    assert r.returncode == 0, r.stderr + r.stdout
    assert "codex ok" in done and "These areas bind" in (p / "scouts/b2/pk_codex/PROMPT.md").read_text()
    assert (p / "scouts/b2/pk_claude/stage2/PROMPT.md").exists()   # an empty first pass still gets stage 2
    assert (p / "scouts/b2/pk_claude/process/frontier.md").exists() or (p / "scouts/b2/pk_claude/frontier.md").exists()


def test_candidates_assemble_and_claude_subset(tmp_path):
    import subprocess, sys, os
    script = os.path.join(os.path.dirname(__file__), "..", "scripts", "candidates.py")
    b = tmp_path / "b"; b.mkdir()
    (b / "codex.md").write_text('```gaps\ngaps:\n- title: "A"\n  question: "qa"\n- title: "B"\n  question: "qb"\n```\n')
    (b / "claude.md").write_text("```gaps\ngaps: []\n```\n")
    (tmp_path / "pi.md").write_text("## idea-board C-0001\n- question: qc\n")
    r = subprocess.run([sys.executable, script, str(b), "--add", str(tmp_path / "pi.md"), "--seed", "0"], capture_output=True, text=True)
    assert r.returncode == 0 and r.stdout.startswith("3 candidates"), r.stderr
    c = (b / "candidates.md").read_text(); k = (b / "keys.md").read_text()
    assert c.count("## K") == 3 and "codex" not in c and "idea-board C-0001" in k
    import json as _j
    cnt = _j.loads((b / "counts.json").read_text())
    assert cnt["codex"] == 2 and cnt["added"] == 1 and cnt["status"]["claude"] == "completed_empty"
    b2 = tmp_path / "b2"; b2.mkdir()
    assert subprocess.run([sys.executable, script, str(b2), "--add", str(tmp_path / "pi.md")], capture_output=True).returncode != 0
    assert subprocess.run([sys.executable, script, str(b2), "--add", str(tmp_path / "pi.md"), "--repair"], capture_output=True).returncode == 0
    assert subprocess.run([sys.executable, script, str(b)], capture_output=True).returncode != 0   # no overwrite
    (b / "gate_codex.md").write_text('```gate\ngate:\n- {id: "K1", verdict: PASS, class: strong}\n'
                                     '- {id: "K2", verdict: REJECT, class: strong}\n- {id: "K3", verdict: MERGE, class: incremental}\n```\n')
    r = subprocess.run([sys.executable, script, str(b), "--claude"], capture_output=True, text=True)
    assert "K1 K3" in r.stdout and (b / "candidates_claude.md").read_text().count("## K") == 2


def test_kit_behind(tmp_path, monkeypatch):
    import importlib.util
    import subprocess as sp
    clone = tmp_path / "clone"
    (clone / "hooks").mkdir(parents=True)
    g = ["git", "-C", str(clone), "-c", "user.name=t", "-c", "user.email=t@t"]
    sp.run(["git", "init", "-q", str(clone)], check=True)
    sp.run(g + ["commit", "-q", "--allow-empty", "-m", "a"], check=True)
    old = sp.run(g + ["rev-parse", "--short", "HEAD"], capture_output=True, text=True).stdout.strip()
    proj = tmp_path / "proj"
    proj.mkdir()
    (proj / "CLAUDE.md").write_text(f"- Kit: {old}\n")
    monkeypatch.chdir(proj)
    monkeypatch.setenv("KIT_TEMPLATE", str(clone))
    spec = importlib.util.spec_from_file_location("w", Path(__file__).parents[1] / "scripts" / "watch.py")
    w = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(w)
    assert w.kit_behind() == ""
    sp.run(g + ["commit", "-q", "--allow-empty", "-m", "b"], check=True)
    assert w.kit_behind().startswith("KIT BEHIND: 1 ")


def test_watch_records_clean_intermediate_end_without_waking(tmp_path):
    root = _watch_proj(tmp_path)
    done = subprocess.Popen(["true"]); done.wait()
    log = root / "r1.log"
    log.write_text("START 100\nEXIT 0 200\n")
    live = subprocess.Popen(["sleep", "30"])
    try:
        (root / "experiments" / "E-0001" / "jobs.jsonl").write_text(
            json.dumps({"run_id": "r1", "where": "local", "pid": done.pid, "log": str(log), "status": "running"}) + "\n"
            + json.dumps({"run_id": "r2", "where": "local", "pid": live.pid, "status": "running"}) + "\n")
        out = _watch(root, "--max", "2", "--poll", "1")
        assert "hourly check" in out and "recorded without waking: E-0001 r1 done" in out
        lines = [json.loads(x) for x in (root / "experiments" / "E-0001" / "jobs.jsonl").read_text().splitlines()]
        assert lines[-1]["run_id"] == "r1" and lines[-1]["status"] == "done"
        live.kill(); live.wait()
        out = _watch(root, "--max", "5")
        assert "WAKE" in out and "r2" in out                 # the last run of the experiment wakes the PI
    finally:
        if live.poll() is None:
            live.kill()


def test_watch_wakes_on_failed_intermediate_end(tmp_path):
    root = _watch_proj(tmp_path)
    done = subprocess.Popen(["true"]); done.wait()
    log = root / "r1.log"
    log.write_text("START 100\nEXIT 3 200\n")
    live = subprocess.Popen(["sleep", "30"])
    try:
        (root / "experiments" / "E-0001" / "jobs.jsonl").write_text(
            json.dumps({"run_id": "r1", "where": "local", "pid": done.pid, "log": str(log), "status": "running"}) + "\n"
            + json.dumps({"run_id": "r2", "where": "local", "pid": live.pid, "status": "running"}) + "\n")
        out = _watch(root, "--max", "5")
        assert "WAKE" in out and "r1" in out
    finally:
        live.kill(); live.wait()


def test_watch_run_pid_is_not_a_stray_whatever_its_status(tmp_path):
    import importlib.util
    root = _watch_proj(tmp_path)
    (root / "experiments" / "E-0001" / "jobs.jsonl").write_text(
        json.dumps({"run_id": "r1", "status": "launched"}) + "\n"
        + json.dumps({"run_id": "r1", "status": "submitted", "pid": os.getpid()}) + "\n")
    spec = importlib.util.spec_from_file_location("w", ROOT / "scripts" / "watch.py")
    w = importlib.util.module_from_spec(spec); spec.loader.exec_module(w)
    seen = {}
    w.strays = lambda known, min_h=2: seen.setdefault("k", set(known)) and {}
    cwd = os.getcwd(); os.chdir(root)
    try:
        w.snapshot(dict(w.CFG))
    finally:
        os.chdir(cwd)
    assert os.getpid() in seen["k"]


def test_resume_shows_organized_goal_section(tmp_path):
    root = tmp_path / "p"; root.mkdir()
    (root / "CHARTER.md").write_text("# C\n## 1. Goal\n<!-- n -->\n### 1.1 Main goal\nBeat X at equal memory.\n"
                                     "### 1.2 Areas\n- KV eviction (G-3)\n## 2. Scope\n- s\n")
    out = subprocess.run(["bash", str(ROOT / "hooks" / "session-start.sh"), str(root)], capture_output=True, text=True).stdout
    assert "Beat X at equal memory" in out and "KV eviction (G-3)" in out and "<!--" not in out


def test_watch_run_alive_while_its_group_lives(tmp_path, monkeypatch):
    """261211-0529: the wrapper pid exited but its child (same session) runs: no end line, no end wake."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import watch
    monkeypatch.chdir(tmp_path)
    w = subprocess.Popen(["setsid", "bash", "-c", "sleep 30 & echo $$"], stdout=subprocess.PIPE, text=True)
    pid = w.stdout.readline().strip(); w.wait()
    try:
        assert not watch.alive(pid) and watch.group_alive(pid)
        d = tmp_path / "experiments" / "E-0001"; d.mkdir(parents=True)
        (d / "x.log").write_text("START 1\n")
        os.utime(d / "x.log", (time.time() - 3600, time.time() - 3600))
        (d / "jobs.jsonl").write_text(json.dumps({"run_id": "r", "where": "local", "pid": int(pid), "log": str(d / "x.log"),
                                                  "status": "running"}) + "\n")
        watch.reconcile()
        assert len((d / "jobs.jsonl").read_text().splitlines()) == 1
    finally:
        subprocess.run(["pkill", "-s", pid])


def test_watch_keeps_helpers_while_a_call_names_the_experiment(tmp_path, monkeypatch):
    """261211-0935: an outcomes row does not close an experiment whose later probe call still runs."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import watch
    monkeypatch.chdir(tmp_path)
    (tmp_path / "knowledge").mkdir(); (tmp_path / "process").mkdir()
    (tmp_path / "knowledge/outcomes.jsonl").write_text(json.dumps({"exp": "E-0435"}) + "\n")
    (tmp_path / "process/calls_running.txt").write_text(f"{os.getpid()} E-0435/exec_p2c out.txt\n")
    assert "E-0435" not in watch.closed_exps()
    (tmp_path / "process/calls_running.txt").write_text("")
    assert "E-0435" in watch.closed_exps()


def test_wake_only_when_unwatched_and_idle(tmp_path, monkeypatch):
    """261211-0448: wake.py wakes a registered project only with no live watch, an idle transcript and no wake turn."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import wake
    proj = tmp_path / "p"; proj.mkdir(); (proj / "CHARTER.md").write_text("x")
    monkeypatch.setattr(wake, "DIR", tmp_path / "wake"); (tmp_path / "wake").mkdir()
    (tmp_path / "wake" / "roots.txt").write_text(f"{proj}\t{proj}\n")
    monkeypatch.setattr(wake, "idle_min", lambda cwd: 100)
    assert wake.state(str(proj), str(proj), [], 45) == "wake"
    assert wake.state(str(proj), str(proj), [(1, ["python3", "scripts/watch.py", "--until", "10:00"], str(proj))], 45) == "watched"
    assert wake.state(str(proj), str(proj), [(1, ["python3", "scripts/watch.py", "--now"], str(proj))], 45) == "wake"
    (tmp_path / "wake" / f"{wake.slug(str(proj))}.pid").write_text(f"{os.getpid()}\n")
    assert wake.state(str(proj), str(proj), [], 45) == "wake turn running"
    (tmp_path / "wake" / f"{wake.slug(str(proj))}.pid").unlink()
    monkeypatch.setattr(wake, "idle_min", lambda cwd: 5)
    assert wake.state(str(proj), str(proj), [], 45).startswith("active")
    (proj / "kit.json").write_text(json.dumps({"wake": False}))
    assert wake.state(str(proj), str(proj), [], 45).startswith("off")


def test_history_estimand_falls_back_for_engine_era_preregs():
    """261212-0500: an engine-era prereg without `- Estimand:` shows its Question or its metrics, not MISSING."""
    import history
    assert history.estimand("- Estimand: d\n") == "d"
    assert history.estimand("- Question: Which?\n") == "(question) Which?"
    assert history.estimand("```predictions\n- claim: C\n  metric: m1\n- metric: m2\n```") == "(metrics) m1, m2"
    assert history.estimand("nothing") == ""


def test_score_runs_on_target(tmp_path):
    ed = _exp(tmp_path, [0.9, 0.8, 0.85], [0.5, 0.5, 0.6])
    (ed / "prereg.md").write_text("- Runs on: dev1\n" + PRE.format(n=3))
    (ed / "prereg.lock").write_text(hashlib.sha256((ed / "prereg.md").read_bytes()).hexdigest() + "  prereg.md\n")
    assert score.score(ed)["verdict"] == "invalid"
    f = ed / "results" / "per_unit.jsonl"
    f.write_text("".join(json.dumps({**json.loads(l), "ran_on": "dev1"}) + "\n" for l in f.read_text().splitlines()))
    assert score.score(ed)["verdict"] == "promote"


def test_watch_unarmed(tmp_path, monkeypatch):
    """--lanes says UNARMED when no waiting watch.py runs in the project root, and stays quiet when one does."""
    sys.path.insert(0, str(ROOT / "scripts"))
    import watch as w
    monkeypatch.chdir(tmp_path)
    root = os.getcwd()
    monkeypatch.setattr(w, "procs", lambda: {1: (0, ["python3", "scripts/watch.py", "--lanes"], root, 1)})
    assert w.unarmed().startswith("UNARMED")
    monkeypatch.setattr(w, "procs", lambda: {1: (0, ["python3", "scripts/watch.py", "--until", "16:30"], root, 1)})
    assert w.unarmed() == ""


def test_template_claude_md_leaves_room():
    """templates/CLAUDE.md with empty fields stays well under the 4.5 KB limit of the rebuilt file (issue 261213-1613)."""
    assert len((ROOT / "templates" / "CLAUDE.md").read_bytes()) <= 4300


def test_no_push_sets_global_idle_channel(tmp_path):
    """--no-push-only turns the idle alert off in the global config and keeps its other keys."""
    g = tmp_path / ".claude.json"; g.write_text('{"keep": 1}')
    subprocess.run([sys.executable, str(ROOT / "scripts" / "install_hook.py"), "--no-push-only", "--quiet", "--no-cron",
                    "--settings", str(tmp_path / "settings.json"), "--global-config", str(g),
                    "--ssh-dir", str(tmp_path / "nossh")], check=True)
    d = json.loads(g.read_text())
    assert d == {"keep": 1, "preferredNotifChannel": "notifications_disabled"}
    assert json.loads((tmp_path / "settings.json").read_text())["agentPushNotifEnabled"] is False


def test_packet_refuses_review_without_dispositions_or_probe(tmp_path):
    """Review N+1 waits for a disposition per issue of review N and for a probe result the review asked for."""
    import os, time
    ed = tmp_path / "experiments" / "E-0001"
    (ed / "calls").mkdir(parents=True)
    (ed / "prereg.md").write_text("# E-0001\n- Sample size: x\n")
    (ed / "review_1.md").write_text('```review\nok_to_lock: false\nissues:\n'
                                    '  - {class: D, flip: "a", bound: "b", issue: "c", closure: "d", severity: blocking}\n'
                                    '  - {class: D, flip: "a", bound: "b", issue: "c", closure: "d", probe: "SE", severity: blocking}\n```\n')
    out = ed / "calls" / "review_2"
    assert len(packet.review_ready(out, tmp_path)) == 2
    (ed / "prereg.md").write_text("# E-0001\n- Review 1 issue 1: rejected — x\n- Review 1 issue 2: accepted — wider\n")
    bad = packet.review_ready(out, tmp_path)
    assert len(bad) == 1 and "probe" in bad[0]
    (ed / "results" / "probes").mkdir(parents=True)
    p = ed / "results" / "probes" / "p1.md"
    p.write_text("SE 1.1\n")
    t = (ed / "review_1.md").stat().st_mtime + 5
    os.utime(p, (t, t))
    assert packet.review_ready(out, tmp_path) == []
    assert packet.review_ready(ed / "calls" / "review_1", tmp_path) == []
    with pytest.raises(SystemExit):
        p.unlink()
        packet.main([str(out), "experiments/E-0001/prereg.md", "--root", str(tmp_path)])


def test_lock_ok_and_followups(tmp_path, monkeypatch):
    """Runs need a lock that names a passing review; gate outcomes nobody acted on are listed."""
    import hashlib, time as _t
    ed = tmp_path / "experiments" / "E-0001"
    ed.mkdir(parents=True)
    (ed / "prereg.md").write_text("# E\n")
    assert packet.lock_ok(ed) == ""
    (ed / "review_1.md").write_text("```review\nok_to_lock: false\nissues: []\n```\n")
    assert "in review" in packet.lock_ok(ed)
    (ed / "prereg.md").write_text("# E\n- Reviewed: review_1, sha256 x\n")
    (ed / "prereg.lock").write_text(hashlib.sha256((ed / "prereg.md").read_bytes()).hexdigest() + "  prereg.md\n")
    assert "without a passing" in packet.lock_ok(ed)
    (ed / "review_1.md").write_text("```review\nok_to_lock: true\nissues: []\n```\n")
    assert packet.lock_ok(ed) == ""
    (ed / "prereg.md").write_text("# E\n- Reviewed: review_1, sha256 x\nedit\n")
    assert "changed after" in packet.lock_ok(ed)
    assert packet.main(["--lock-ok", str(ed)]) == 1
    import watch
    b = tmp_path / "scouts" / "b1"
    b.mkdir(parents=True)
    (b / "candidates.md").write_text("## K1\n")
    g = '```gate\ngate:\n- {id: "K1", verdict: %s, class: strong, accept_if: ""}\n```\n'
    (b / "gate_codex.md").write_text(g % "PARK")
    (b / "gate_claude.md").write_text(g % "PASS")
    old = _t.time() - 3 * 3600
    for f in b.iterdir():
        os.utime(f, (old, old))
    monkeypatch.chdir(tmp_path)
    assert any("no dispositions" in x for x in watch.followups())
    (b / "dispositions.md").write_text("- K1: parked, waiting\n")
    assert any("PARK" in x for x in watch.followups())
    (b / "dispositions.md").write_text("- K1: parked; feasibility check E-0002 assigned\n")
    assert watch.followups() == []


def test_install_hook_refuses_project_copy(tmp_path):
    """A project's copy of install_hook.py never installs the user-level hook or the cron wake."""
    import shutil as _sh
    (tmp_path / "scripts").mkdir()
    (tmp_path / "hooks").mkdir()
    (tmp_path / "CHARTER.md").write_text("x\n")
    _sh.copy(ROOT / "scripts" / "install_hook.py", tmp_path / "scripts" / "install_hook.py")
    s = tmp_path / "settings.json"
    r = subprocess.run([sys.executable, str(tmp_path / "scripts" / "install_hook.py"), "--settings", str(s), "--no-cron",
                        "--ssh-dir", str(tmp_path / "ssh"), "--global-config", str(tmp_path / "g.json")],
                       capture_output=True, text=True)
    assert r.returncode == 1 and "refused" in r.stdout and not s.exists()
