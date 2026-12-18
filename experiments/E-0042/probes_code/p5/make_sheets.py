# p5 step 4: contact sheets (diagnosis only). One JPEG per pair: rows = incumbent third-person, incumbent wrist, plain third-person, plain wrist; columns = the same steps (about 12, densest around the first closing), step number on every frame. Also a text line per step of the log: finger opening (m), hand-to-nearest-goal-object distance (m), held flags, gripper command.
# usage: python make_sheets.py CL5DIR SHEETS.json OUTDIR   (PIL, numpy; the pictures are 256x256, shown at 128)
import sys, os, json, numpy as np
from PIL import Image, ImageDraw
CL, SH, OUT = sys.argv[1:4]; os.makedirs(OUT, exist_ok=True); S = json.load(open(SH)); Z = 128
def tile(a, step, tag=None):
    im = Image.fromarray(a).resize((Z, Z)); d = ImageDraw.Draw(im); d.rectangle([0, 0, 58, 12], fill=(0, 0, 0)); d.text((2, 0), f't={step}', fill=(255, 255, 0)); return im
def facts(L, t):
    fing = L['fing'][t]; hand = L['hand'][t]; op = L['opos'][t]; dist = np.linalg.norm(op - hand[None], axis=-1); return dict(fing=[round(float(x), 3) for x in fing], hand_obj_cm=[round(100 * float(x), 1) for x in dist], held=[bool(x) for x in L['held'][t]], grip_cmd=round(float(L['act'][t][6]), 2))
def sheet(name, rows, steps, fn):
    W = 12 * Z; Hh = len(rows) * Z; im = Image.new('RGB', (len(steps) * Z, Hh), (30, 30, 30)); info = {}
    for r, (label, fr, L) in enumerate(rows):
        for c, st in enumerate(steps):
            im.paste(tile(fr['pix'][list(fr['steps']).index(st), r % 2], st), (c * Z, r * Z))
        for h in (0, 1): pass
    d = ImageDraw.Draw(im)
    for r, (label, _, _) in enumerate(rows): d.text((2, r * Z + Z - 12), label, fill=(0, 255, 255))
    im.save(fn, quality=70, optimize=True); return os.path.getsize(fn)
rep = {}
for p in S['pairs']:
    steps = p['steps']; fr = {h: np.load(f"{CL}/{h}/c{p['cell']}_i{p['init']}_PP_frames.npz") for h in ('incumbent', 'plain')}; L = {h: np.load(f"{CL}/{h}/c{p['cell']}_i{p['init']}_PP.npz") for h in ('incumbent', 'plain')}
    # rows: for each head, third-person (camera 0 = agentview) then wrist (camera 1)
    W_ = len(steps) * Z; im = Image.new('RGB', (W_, 4 * Z), (30, 30, 30)); d = ImageDraw.Draw(im); info = {}
    for hi, h in enumerate(('incumbent', 'plain')):
        for ci in (0, 1):
            for c, st in enumerate(steps): im.paste(tile(fr[h]['pix'][list(fr[h]['steps']).index(st), ci], st), (c * Z, (2 * hi + ci) * Z))
            d.text((2, (2 * hi + ci) * Z + Z - 12), f"{h} {'third-person' if ci == 0 else 'wrist'}", fill=(0, 255, 255))
        info[h] = {st: facts(L[h], st) for st in steps}
    fn = f"{OUT}/sheet_c{p['cell']}_i{p['init']}_{p['why'].replace(' ', '_')}.jpg"; im.save(fn, quality=72, optimize=True); rep[fn] = dict(size=os.path.getsize(fn), width=im.size[0], pair=p, facts=info)
s = S['soup']; fr = np.load(f"{CL}/incumbent/c{s['cell']}_i{s['init']}_CC_frames.npz"); L = np.load(f"{CL}/incumbent/c{s['cell']}_i{s['init']}_CC.npz")
open_ = L['fing'].sum(-1) if L['fing'].ndim > 1 else L['fing']
rep['soup_log'] = {int(t): facts(L, int(t)) for t in fr['steps']}; json.dump(rep, open(f'{OUT}/sheets_facts.json', 'w'), indent=1, default=str)
for fn, r in rep.items():
    if fn != 'soup_log': print(os.path.basename(fn), r['size'], r['width'])
# extra soup episode (incumbent, nominal view; p4's hold flag was blind on the two soup tasks): 12 of the saved steps (every 10) around the first finger closing found in the log (opening = fing[0] - fing[1] below 0.04 for at least 5 steps)
op = L['fing'][:, 0] - L['fing'][:, 1]; run = 0; tc = None
for t in range(1, len(op)):
    run = run + 1 if op[t] < 0.04 else 0
    if run >= 5: tc = t - 4; break
avail = [int(x) for x in fr['steps']]; tcn = tc if tc is not None else avail[len(avail) // 2]; want = sorted({min(avail, key=lambda a: abs(a - (tcn + o))) for o in (-60, -40, -30, -20, -10, 0, 10, 20, 30, 50, 80, 120)})
im = Image.new('RGB', (len(want) * Z, 2 * Z), (30, 30, 30)); d = ImageDraw.Draw(im)
for ci in (0, 1):
    for c, st in enumerate(want): im.paste(tile(fr['pix'][avail.index(st), ci], st), (c * Z, ci * Z))
    d.text((2, ci * Z + Z - 12), f"incumbent nominal {'third-person' if ci == 0 else 'wrist'}", fill=(0, 255, 255))
fn = f"{OUT}/sheet_soup_c{s['cell']}_i{s['init']}_CC.jpg"; im.save(fn, quality=72, optimize=True); rep2 = json.load(open(f'{OUT}/sheets_facts.json')); rep2['soup'] = dict(first_closing_step_from_log=tc, steps=want, opening_m={int(t): round(float(op[t]), 4) for t in want}, facts={t: facts(L, t) for t in want}, size=os.path.getsize(fn), end_t=int(len(op)), end_held=[bool(x) for x in L['held'][-1]]); json.dump(rep2, open(f'{OUT}/sheets_facts.json', 'w'), indent=1, default=str); print('soup sheet', os.path.basename(fn), os.path.getsize(fn), 'first closing step', tc)
