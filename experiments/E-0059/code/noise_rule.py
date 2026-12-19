# E-0059 p7 part 4: the flow-noise rule. One stream per episode, seeded from the cell id; the k-th decision of the episode uses the k-th block of H*A = 112 values of that stream.
# Same rule on the Pi server (pi_policy_server_p7.py), in the client record (rt_eval_p7.py) and in the simulator's host head. For seed 0 and pos 0 the block is the old server's first block (np.random.default_rng(0).standard_normal(112)).
import numpy as np
N=112
def cell_seed(task,init,run_seed=5000):
    """integer seed of one cell: run seed (5000) * 10**6 + task * 100 + init (init < 100; unique per (task, init) for task < 10**4)"""
    assert 0<=init<100 and 0<=task<10**4
    return int(run_seed)*10**6+int(task)*100+int(init)
class Stream:
    """order-independent: block pos of the stream of `seed`; a cached generator is used only when pos is the next one in line, else the stream is replayed from its start"""
    def __init__(s): s.g={}
    def block(s,seed,pos):
        g=s.g.get(seed)
        if g is None or g[1]!=pos:
            rng=np.random.default_rng(int(seed))
            if pos: rng.standard_normal(pos*N)
            g=[rng,pos]
        a=g[0].standard_normal(N).astype(np.float32); g[1]=pos+1; s.g[seed]=g; return a
def block(seed,pos):
    rng=np.random.default_rng(int(seed))
    if pos: rng.standard_normal(pos*N)
    return rng.standard_normal(N).astype(np.float32)
