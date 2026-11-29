#!/bin/bash
# Runs one rt_eval_exp job in the prepared environment. Arguments pass straight through.
# Stop guards (stop a run without kill): STOP_ES makes jobs with --resid exit at once; STOP_RL does the same for --rlrec jobs.
case " $* " in *" --resid "*) [ -f /SSD/dl_imp_vla/es/STOP_ES ] && exit 3;; esac
case " $* " in *" --rlrec "*) [ -f /SSD/dl_imp_vla/es/STOP_RL ] && exit 3;; esac
# --jump jobs (P-JD g234, split over two launchers on 2026-11-27): skip a job whose output already exists
case " $* " in *" --jump "*) o_="${@: -1}"; [ -s "$o_" ] && exit 0;; esac
case " $* " in *" --initpos "*) o_="${@: -1}"; [ -s "$o_" ] && exit 0;; esac
# LIBERO-PRO suites (libero_*_swap / _object / _lan / _task) exist only in env_pro: route them there instead of failing at env creation
# (2026-11-29: g270's official-swap lines went through this wrapper and all failed)
case " $* " in *" --suite libero_"*"_swap "*|*" --suite libero_"*"_object "*|*" --suite libero_"*"_lan "*|*" --suite libero_"*"_task "*) exec /SSD/dl_imp_vla/rt_run_pro.sh "$@";; esac
# --takeover collection jobs (2026-11-29, P-CFBC run by two launchers): an atomic per-output lock, so a job runs once
case " $* " in *" --takeover "*) o_="${@: -1}"; [ -s "$o_" ] && exit 0; mkdir "$o_.lock" 2>/dev/null || exit 0;; esac
. /SSD/dl_imp_vla/renv.sh; unset CUDA_VISIBLE_DEVICES; cd /tmp
exec /SSD/dl_imp_vla/env/bin/python -W ignore /NAS/SJ/POSTECH/dl_imp/project/rt_gate/rt_eval_exp.py "$@"
