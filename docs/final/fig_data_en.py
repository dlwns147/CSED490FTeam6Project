# Deck backup: the two data ingredients besides DAgger (varied scenes, paraphrases). Run from docs/final.
# Camera views: figures/campose_views_0_20_40.png. Paraphrase: baselines/paraphrases_spatial.json task 0 (written before any run).
import json
import matplotlib; matplotlib.use('Agg'); import matplotlib.pyplot as plt, numpy as np
from matplotlib.patches import FancyBboxPatch, Ellipse
from PIL import Image
OURS = '#2563C9'; TEACH = '#CC79A7'; INK = '#14213D'; MUTED = '#404040'
plt.rcParams['font.family'] = 'DejaVu Sans'
views = np.asarray(Image.open('../../figures/campose_views_0_20_40.png').convert('RGB'))
para = json.load(open('../../baselines/paraphrases_spatial.json'))['0']
fig, ax = plt.subplots(figsize=(9, 4.4)); ax.set(xlim=(0, 100), ylim=(0, 48)); ax.axis('off')
def text(y, title, line):
    ax.text(56, y + 4, title, fontsize=13, weight='bold', color=INK, va='center')
    ax.text(56, y - 2.5, line, fontsize=11, color=MUTED, va='center', linespacing=1.3)
# 2. varied scenes
y = 33
ax.imshow(views, extent=(2, 50, y - 4, y + 12))
text(y + 4, 'Teacher rollouts in varied scenes', 'e.g. the camera moved;\nalso layout and appearance')
# 3. paraphrased instructions
y = 9
for yy, s, c in ((y + 6, 'pick up the black bowl between the plate and the ramekin and place it on the plate', '#7A7F8C'), (y - 4, para, TEACH)):
    ax.add_patch(FancyBboxPatch((2, yy - 3.6), 48, 7.2, boxstyle='round,pad=0.2,rounding_size=1', fc=c, ec='none'))
    words = s.split(); half = len(words) // 2
    ax.text(26, yy, '"' + ' '.join(words[:half]) + '\n' + ' '.join(words[half:]) + '"', ha='center', va='center', fontsize=9, color='white', linespacing=1.2)
ax.text(26, y + 0.9, '↓ same task', ha='center', va='center', fontsize=9, color=MUTED)
text(y + 1, 'Paraphrased instructions', 'same task, different words')
fig.savefig('fig/en_data.png', dpi=200, bbox_inches='tight', facecolor='#FFFFFF'); print('ok')
