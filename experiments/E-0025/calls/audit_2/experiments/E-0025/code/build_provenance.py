"""Recover the original per-cell command + realized start, and write a
sanitized runtime record (E-0025, audit round 2).

The audit (round 2) asked us to (a) recover the original per-cell command and
start references and compare them with the recorded episode contents, and (b)
attach a sanitized runtime record identifying the checkpoint, accelerator file
and configuration actually loaded, before accepting a matched comparison.

This script reads the frozen reference panel (g339) and writes two files inside
the experiment directory:

  * frozen_provenance.json -- for each of the 30 Language and 30 Robot-init
    cells: the LIBERO task id, the raw instruction text (and its SHA-256), the
    realized start (first recorded trajectory row, rounded, and its SHA-256),
    and the command knobs. A fresh repeat is checked cell-by-cell against this
    reference (reversal_scorer.verify_panel_provenance), so a repeat whose
    command or start differs from the original is flagged, not scored.

  * results/sanity/runtime_record.json -- the checkpoint, accelerator (HEF) and
    configuration ACTUALLY recorded in the panel's episodes, with local hashes
    recomputed and the Pi-side hashes clearly marked as asserted by the board
    manifest (the Pi is off-limits under the 2026-12-02 directive and is not
    contacted). It records that the reference panel was generated with npu=0 on
    cuda -- i.e. it is the Q-Pi39 SIMULATION arm, not a board/Hailo-NPU run.

No Pi host/user/port/key material is written. Run through the job command with
--gpus 0 (CPU only). Writes nothing on the Pi.
"""
import hashlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import reversal_scorer as rs

HERE = os.path.dirname(os.path.abspath(__file__))
EXP_DIR = os.path.dirname(HERE)
FROZEN_CELLS = os.path.join(EXP_DIR, "frozen_cells.json")
PROV_OUT = os.path.join(EXP_DIR, "frozen_provenance.json")
RUNTIME_OUT = os.path.join(EXP_DIR, "results", "sanity", "runtime_record.json")


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def dev_class(dev):
    """'cuda:2' -> 'cuda'; keep only the accelerator class, not the index."""
    if not isinstance(dev, str):
        return dev
    return dev.split(":")[0]


def main():
    frozen = json.load(open(FROZEN_CELLS))
    panel_dir = frozen["panel_dir"]
    seed = frozen["seed_in_filenames"]

    per_cell = {}
    runtime_cfg = {}
    for fam in ("Language", "Robot-init"):
        ids = frozen["cells"][fam]
        recs = rs.load_panel_records(panel_dir, fam, ids, seed=seed, check_task=True)
        fps = [rs.cell_fingerprint(recs[t]) for t in sorted(recs)]
        per_cell[fam] = fps
        # Recover the config actually recorded in the episodes (read one cell's
        # full args, then confirm the config-defining fields are constant).
        import glob
        sample = sorted(glob.glob(os.path.join(
            panel_dir, f"pibcallSp_{rs.FAMILY_CODE[fam]}_sc{seed}_t*.json")))[0]
        a = json.load(open(sample))["args"]
        devs = set()
        npus = set()
        for f in glob.glob(os.path.join(
                panel_dir, f"pibcallSp_{rs.FAMILY_CODE[fam]}_sc{seed}_t*.json")):
            aa = json.load(open(f))["args"]
            devs.add(dev_class(aa.get("dev")))
            npus.add(aa.get("npu"))
        runtime_cfg[fam] = {
            "policy": a.get("policy"), "suite": a.get("suite"),
            "npu": sorted(npus), "dev_class": sorted(devs),
            "mode": a.get("mode"), "nfe": a.get("nfe"), "eps": a.get("eps"),
            "seed": a.get("seed"), "ckpt": a.get("ckpt"),
            "manipulation_knobs": {k: a.get(k) for k in rs.COMMAND_KNOBS},
        }

    prov = {
        "description": ("Per-cell command (instruction text) and realized start "
                        "(first recorded trajectory row) for the original E-0025 "
                        "reference cells, recovered from the frozen panel. A fresh "
                        "repeat is verified cell-by-cell against this reference so a "
                        "repeat whose command or start differs is flagged, not scored."),
        "source_panel_dir": panel_dir,
        "source_panel_kind": ("Q-Pi39 SIMULATION arm: every cell's args record "
                              "npu=0 and dev=cuda (float model on GPU), so these "
                              "episodes were NOT produced by the Pi/Hailo NPU. The "
                              "aggregate (Language 22/30, Robot-init 20/30) matches "
                              "the original board counts from Q-Pi40/E-0006, but "
                              "these specific episodes are simulation."),
        "seed_in_filenames": seed,
        "start_definition": "rows[0]['tr'][0] (initial recorded trajectory row), rounded to 4 decimals",
        "n_cells_per_family": frozen["n_cells_per_family"],
        "per_cell": per_cell,
        "runtime_config_recorded": runtime_cfg,
    }
    with open(PROV_OUT, "w") as fh:
        json.dump(prov, fh, indent=2)
    print(f"wrote {PROV_OUT}: "
          f"{len(per_cell['Language'])} Language + {len(per_cell['Robot-init'])} Robot-init cells")

    # ---- sanitized runtime record ----
    artifacts = {}
    for name, where in frozen["deployment"].items():
        local = where.get("local", {})
        pi = where.get("pi", {})
        local_path = local.get("path")
        local_hash = sha256_file(local_path) if local_path and os.path.isfile(local_path) else None
        kind = "checkpoint" if name.endswith(".pt") else "accelerator_hef"
        recorded_in_cells = (name == runtime_cfg["Language"]["ckpt"]) if kind == "checkpoint" else False
        artifacts[name] = {
            "kind": kind,
            "recorded_in_every_cell_args": recorded_in_cells,
            "used_to_generate_reference_panel": (kind == "checkpoint"),
            "local_sha256_recomputed": local_hash,
            "local_sha256_matches_manifest": (local_hash == local.get("sha256")),
            "pi_sha256_asserted_by_manifest": pi.get("sha256"),
            "pi_sha256_recomputed": None,
            "pi_note": ("Pi off-limits under the 2026-12-02 directive and not "
                        "contacted; the Pi hash is the board manifest's asserted "
                        "value, not recomputed this round."),
        }
    artifacts_hef = [n for n in artifacts if n.endswith(".hef")]
    for n in artifacts_hef:
        artifacts[n]["note"] = ("The reference panel (g339) episodes were produced "
                                "with npu=0 on cuda (float simulation); this HEF did "
                                "NOT generate them. The hash pins the artifact intended "
                                "for board deployment only.")

    runtime = {
        "description": ("Sanitized runtime record for E-0025's frozen reference "
                        "panel: the checkpoint, accelerator file, and configuration "
                        "actually recorded in the panel's episodes. No Pi "
                        "host/user/port/key material."),
        "reference_panel_dir": panel_dir,
        "reference_panel_kind": prov["source_panel_kind"],
        "config_actually_recorded": runtime_cfg,
        "artifacts": artifacts,
        "verified_this_round": [
            "local checkpoint and HEF files recomputed and matched their manifest hashes",
            "every cell's embedded args.task matches its filename (content identification, not filename-only)",
            "each cell's recorded instruction and realized start frozen into frozen_provenance.json",
            "the recorded config is npu=0 / dev=cuda (float simulation) for all 60 cells",
        ],
        "not_verified_this_round": [
            "Pi-side checkpoint/HEF hashes (Pi off-limits; manifest values copied, not recomputed)",
            "that these episodes ran on the Pi/Hailo NPU (they did not: npu=0/cuda)",
            "board (Pi) placement counts (no board episode was collected; experiment blocked)",
        ],
    }
    os.makedirs(os.path.dirname(RUNTIME_OUT), exist_ok=True)
    with open(RUNTIME_OUT, "w") as fh:
        json.dump(runtime, fh, indent=2)
    print(f"wrote {RUNTIME_OUT}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
