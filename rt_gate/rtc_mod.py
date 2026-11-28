# Training-time real-time chunking (Black et al. 2025, arXiv 2512.05964) for our flow head: the policy also sees which
# leading actions of the chunk are already committed (a 0/1 mask over the H steps); those positions hold the clean actions.
import torch,torch.nn as nn
class InpWithMask(nn.Module):
    def __init__(s,inp,H):
        super().__init__(); s.inp=inp; s.pm=nn.Linear(H,inp.out_features,bias=False); nn.init.zeros_(s.pm.weight); s.mask=None
    def forward(s,x):
        h=s.inp(x); return h if s.mask is None else h+s.pm(s.mask)
def add_mask(p,H=16): p.inp=InpWithMask(p.inp,H); return p
