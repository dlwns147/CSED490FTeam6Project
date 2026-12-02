# E-0023 reconstruction library: shared scorer + ground-truth builders.
# C-0036: did a record mismatch (source command, scored candidate id, or saved prediction)
# cause an original E-0018 selector choice to be scored wrong as a failure?
#
# An "item" is one archived selector decision:
#   id            : variant id (also the g339 board-panel task id)
#   choice        : the archived output string the selector produced (saved prediction)
#   scoring_key   : the command string E-0018 compared the choice against (v['base'])
#   true_source   : the canonical command independently reconstructed from the benchmark
# Historical rule : scored_correct = (choice == scoring_key)        [exact string match]
# Corrected rule  : true_correct   = (choice == true_source)
# A VERIFIED FALSE ERROR is an item recorded wrong (scored_correct False) whose choice
# independently decodes to the true source (true_correct True): a correct pick marked wrong
# because the scoring key (or another record) was defective.
import json, glob, re, os

ROOT = '/NAS/SJ/POSTECH/dl_imp/project'
BDDL = '/SSD/dl_imp_vla/bench/libero_plus/libero/libero/bddl_files/libero_spatial'
G339 = '/SSD/dl_imp_vla/rt/g339'
CLASSIFICATION = '/SSD/dl_imp_vla/bench/libero_plus/libero/libero/benchmark/task_classification.json'

def norm(s):
    """Normalisation used only for matching free-text paraphrases to the benchmark;
    the historical scoring rule itself is exact string equality on the catalog commands."""
    return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()

def load_catalog():
    return list(json.load(open(f'{ROOT}/baselines/data/spatial_instructions.json')).values())

def load_variants():
    return json.load(open(f'{ROOT}/rt_gate/spatial_language_variants.json'))

def build_bddl_reference():
    """Independent source-command reference: map each LIBERO-Plus Spatial *language* paraphrase
    (the (:language ...) field of its bddl) to the base task read from the bddl FILE NAME.
    This uses neither the variant file's `base` column nor its `id` column, so it is an
    external check of the scoring key."""
    lang_re = re.compile(r'\(:language\s+(.*?)\)\s*$', re.M)
    ref = {}          # normalised paraphrase -> base command
    conflicts = []
    for f in glob.glob(BDDL + '/*_language_*.bddl'):
        stem = os.path.basename(f)[:-5]
        base = re.sub(r'_language_\d+$', '', stem).replace('_', ' ')
        m = lang_re.search(open(f).read())
        if not m:
            continue
        k = norm(m.group(1))
        if k in ref and ref[k] != base:
            conflicts.append((k, ref[k], base))
        ref[k] = base
    return ref, conflicts

def panel_ids():
    return sorted(int(f.split('_t')[-1][:-5]) for f in glob.glob(f'{G339}/pibcallSp_Langu_*.json'))

def g339_desc():
    out = {}
    for f in glob.glob(f'{G339}/pibcallSp_Langu_*.json'):
        pid = int(f.split('_t')[-1][:-5])
        out[pid] = json.load(open(f))['desc']
    return out

def classification_language():
    cl = json.load(open(CLASSIFICATION))['libero_spatial']
    def base_from_name(name):
        m = re.match(r'(.*)_language_\d+_view', name)
        return (m.group(1) if m else name).replace('_', ' ')
    return {e['id']: base_from_name(e['name']) for e in cl if e['category'] == 'Language Instructions'}

# ---- the scorer under test (exact historical rule) --------------------------------------
def score_item(choice, scoring_key, true_source, recorded_output_present=True):
    """Return (scored_correct, true_correct, verdict) for one item.
    verdict in {agree_correct, agree_wrong, false_error, false_credit, unresolved}."""
    if not recorded_output_present or choice is None:
        return (None, None, 'unresolved')
    scored_correct = (choice == scoring_key)
    true_correct = (choice == true_source)
    if scored_correct and true_correct:
        v = 'agree_correct'
    elif (not scored_correct) and (not true_correct):
        v = 'agree_wrong'
    elif (not scored_correct) and true_correct:
        v = 'false_error'
    else:
        v = 'false_credit'
    return (scored_correct, true_correct, v)
