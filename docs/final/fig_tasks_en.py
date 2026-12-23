# Deck setup slide: one example scene per LIBERO suite (front camera, 0.5 s into demo/old_2026-11/*_10cms.mp4;
# original LIBERO look, LIBERO-PRO changes appearance and wording). Run from docs/final.
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, matplotlib.image as mpimg
INK, MUTED = '#14213D', '#5A6478'
T = [('spatial_t0', 'Spatial', 'same objects, new layouts', '"pick up the black bowl between\nthe plate and the ramekin and\nplace it on the plate"'),
     ('object_t0', 'Object', 'many different objects', '"pick up the alphabet soup\nand place it in the basket"'),
     ('libero10_t4', 'LIBERO-10', 'long, two-step tasks', '"put the white mug on the left plate\nand put the yellow and white mug\non the right plate"')]
fig, axs = plt.subplots(1, 3, figsize=(10, 4.6))
for ax, (f, name, what, ins) in zip(axs, T):
    ax.imshow(mpimg.imread(f'fig/tasks/{f}.png')); ax.set_xticks([]); ax.set_yticks([])
    for s in ax.spines.values(): s.set_visible(False)
    ax.set_title(name, fontsize=15, weight='bold', color=INK, pad=24)
    ax.text(.5, 1.03, what, transform=ax.transAxes, ha='center', va='bottom', fontsize=11, color=MUTED)
    ax.text(.5, -.04, ins, transform=ax.transAxes, ha='center', va='top', fontsize=10, color=INK, style='italic', linespacing=1.2)
fig.subplots_adjust(wspace=.12)
fig.savefig('fig/en_tasks.png', dpi=200, bbox_inches='tight', facecolor='white'); print('ok')
