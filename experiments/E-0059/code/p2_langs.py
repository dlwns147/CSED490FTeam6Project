# E-0059 p2 part 3 (gs09, no simulator): the instruction string of every Spatial variant as the harness would read it (benchmark task.language), for all 2402 variants.
import json
from libero.libero import benchmark
bm=benchmark.get_benchmark_dict()['libero_spatial'](); json.dump({i:t.language for i,t in enumerate(bm.tasks)},open('/SSD/dl_imp_vla/e59p2/langs.json','w')); print(len(bm.tasks),bm.tasks[1002].language)
