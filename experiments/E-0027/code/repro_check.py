#!/usr/bin/env python3
"""E-0027 known-answer test: re-run g360's perturbed draw 0 (noise_seed 0) through the same runner/server and compare
with the stored g360 rollout (outcome, length, action trace). Same args as run_teacher.py; only PLAN differs."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import run_teacher as rt
rt.PLAN = [('pert', 0)]
rt.main()
