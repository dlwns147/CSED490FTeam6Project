# E-0059 p3 part 5 (gs09): per-episode elapsed seconds printed by the harness at the end of each episode (time since the episode loop started, env creation excluded) from the .log files of g359 and g379, and the last log mtime.
import glob,re,json,os,sys
out={}
for run,pat in (('g359','/SSD/dl_imp_vla/rt/g359/piturbobcSp_*_t*.log'),('g379','/SSD/dl_imp_vla/rt/g379/pt_*_t*.log')):
    for f in glob.glob(pat):
        t=int(re.search(r'_t(\d+)\.log',f).group(1)); sec=None
        for l in open(f,errors='ignore'):
            m=re.match(r"^(remote|pi) \d+ \d+ \{.*\} (\d+)\s*$",l)
            if m: sec=int(m.group(2))
        out[f'{run}:{t}']=dict(sec=sec,mtime=os.path.getmtime(f))
json.dump(out,open(sys.argv[1],'w')); print(len(out),sum(v['sec'] is None for v in out.values()))
