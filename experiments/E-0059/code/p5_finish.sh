#!/bin/bash
# E-0059 p5 finisher (started with kit.sh bg from the project root): waits for the end line of E-0059-p5-board in jobs.jsonl, then builds results/probes/p5_tables.md and p5.md from the fetched run, releases GPU lane 0, removes the container work dir and the scratch copies.
E=experiments/E-0059; J=$E/jobs.jsonl
until grep -q '"run_id": "E-0059-p5-board", "status"' $J; do sleep 30; done
sleep 5
python3 $E/code/p5_read.py > $E/results/probes/p5/read.log 2>&1; rc=$?
python3 - "$rc" <<'PY'
import sys,json,os,re
E='experiments/E-0059/'; P=E+'results/probes/'; rc=int(sys.argv[1])
end=[json.loads(l) for l in open(E+'jobs.jsonl') if '"run_id": "E-0059-p5-board"' in l and '"status"' in l][-1]
O=P+'p5/out/'; n=len([l for l in open(O+'times.txt')]) if os.path.exists(O+'times.txt') else 0
ok=(rc==0 and end['status']=='done' and n==16 and os.path.exists(O+'part3_ours.json') and os.path.exists(O+'part3_rival.json'))
tab=open(P+'p5_tables.md').read() if os.path.exists(P+'p5_tables.md') else ''; i=tab.find('# E-0059 p5 — tables'); ans,rest=(tab[:i],tab[i:]) if i>0 else ('',tab)
cl=open(O+'cleanup.txt').read().strip() if os.path.exists(O+'cleanup.txt') else 'no cleanup.txt'
why='' if ok else f'\n\n**FAILED/INCOMPLETE**: job status {end["status"]} rc {end.get("rc")}, episodes with a time line {n} of 16, reader rc {rc}; see results/probes/p5/E-0059-p5-board.log and p5/out/.\n'
body=f"status: {'probed' if ok else 'failed'}\n\n"+ans+'\n'+open(P+'p5_head.md').read()+why+f'\n\n## Pi after the run (cleanup.txt)\n```\n{cl}\n```\n\n'+open(P+'p5_part1.md').read()+'\n\n'+rest
open(P+'p5.md','w').write(body)
PY
echo "{\"exp\": \"E-0059\", \"event\": \"release\", \"lanes\": \"gs09:0\", \"call\": \"exec_p5\", \"at\": \"$(date +%Y-%m-%dT%H:%M)\"}" >> $J
ssh gs02-gs09 "docker exec dlimp rm -rf /SSD/dl_imp_vla/work/E-0059" ; rm -rf /login-scratch/claude-9112/s/036138878885/scratchpad/p5t /login-scratch/claude-9112/s/036138878885/scratchpad/pi_policy_server_pi.py
echo "finisher done $(date)"
