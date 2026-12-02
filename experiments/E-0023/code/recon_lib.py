# E-0023 reconstruction library: shared scorer, decoder, and ground-truth builders.
# C-0036: did a record mismatch (source command, scored candidate id, or saved prediction)
# cause an original E-0018 selector choice to be scored wrong as a failure?
#
# An "item"/"decision" is one archived selector output for one variant:
#   id            : variant id (also, for the 30 board-panel cells, the g339 rollout task id)
#   out_id        : the archived output. In the real E-0018 data this is the chosen command
#                   STRING (p_canon.py dumped cat[i] directly); in the synthetic sanity
#                   fixtures it can be an integer INDEX into a candidate table, so the
#                   "decode" link (index -> command) can be exercised.
#   scoring_key   : the command string E-0018 compared the choice against (variant 'base')
#   true_source   : the canonical command independently reconstructed from the benchmark
#                   task definition, located by STABLE IDENTIFIER (not by fuzzy text match)
# Historical rule : scored_correct = (decoded_choice == scoring_key)    [exact string match]
# Corrected rule  : true_correct   = (decoded_choice == true_source)
# A VERIFIED FALSE ERROR is a decision recorded wrong (scored_correct False) whose output
# independently decodes to the true source (true_correct True): a correct pick scored wrong
# because the scoring key (or another record) was defective.
#
# IMPORTANT (coverage honesty): confirming a false error requires an INDEPENDENT record of the
# original decoded choice (a raw ranking, chooser response, or saved verdict). E-0018 archived
# none of these -- only the final choice string for the 30 panel cells -- so for every real
# decision the decode link is unverifiable and must be marked unresolved. The scorer's decode
# path is therefore validated only on synthetic fixtures (sanity.py), per the prereg.
import json, glob, re, os, hashlib

ROOT = '/NAS/SJ/POSTECH/dl_imp/project'
BDDL = '/SSD/dl_imp_vla/bench/libero_plus/libero/libero/bddl_files/libero_spatial'
G339 = '/SSD/dl_imp_vla/rt/g339'
CLASSIFICATION = '/SSD/dl_imp_vla/bench/libero_plus/libero/libero/benchmark/task_classification.json'

_lang_re = re.compile(r'\(:language\s+(.*?)\)\s*$', re.M)


def norm(s):
    """Normalisation used only for matching free-text paraphrases to the benchmark;
    the historical scoring rule itself is exact string equality on the catalog commands."""
    return re.sub(r'[^a-z0-9]+', ' ', s.lower()).strip()


def sha256(path):
    h = hashlib.sha256()
    with open(path, 'rb') as f:
        for chunk in iter(lambda: f.read(1 << 20), b''):
            h.update(chunk)
    return h.hexdigest()


def load_catalog():
    """The 10 Spatial training commands; list index == the catalog id the selectors used."""
    return list(json.load(open(f'{ROOT}/baselines/data/spatial_instructions.json')).values())


def load_variants():
    return json.load(open(f'{ROOT}/rt_gate/spatial_language_variants.json'))


def load_classification():
    return json.load(open(CLASSIFICATION))['libero_spatial']


def benchmark_pin():
    """Pin the exact inputs this reconstruction read, so the join can be reproduced byte-for-byte
    (the benchmark revision / split are not git-tracked here; content hashes are the best pin)."""
    def entry(p):
        return {'path': p, 'sha256': sha256(p), 'bytes': os.path.getsize(p)}
    return {
        'task_classification_json': entry(CLASSIFICATION),
        'variants_json': entry(f'{ROOT}/rt_gate/spatial_language_variants.json'),
        'catalog_json': entry(f'{ROOT}/baselines/data/spatial_instructions.json'),
        'bddl_language_files': len(glob.glob(BDDL + '/*_language_*.bddl')),
        'g339_panel_files': len(glob.glob(f'{G339}/pibcallSp_Langu_*.json')),
    }


def _base_and_lang_from_name(name):
    """A LIBERO-Plus task name like
    'pick_up_..._and_place_it_on_the_plate_language_7_view_0_0_100_0_0_initstate_0'
    -> (base command, language index, filename stem) or None if not a Language task."""
    m = re.match(r'(.*)_language_(\d+)_view', name)
    if not m:
        return None
    return m.group(1).replace('_', ' '), int(m.group(2)), m.group(1)


def build_reference_by_id(offset=1):
    """Stable-identifier source reference (resolves blocking issue 3).

    For each variant id, resolve its EXACT benchmark task definition:
        variant id -> task_classification.json id (= variant id + offset)
                   -> task name (gives base task + language index)
                   -> the matching '<base>_language_<n>.bddl' file
                   -> that file's (:language ...) paraphrase.
    The task is located by the stable id, and the SOURCE COMMAND is read from the benchmark
    (the task name / bddl filename), using neither the variant file's 'base' nor its 'text'.
    offset defaults to +1 (the established variant->classification numbering); offset=0 is used
    only to demonstrate that +1 is the correct offset.

    Returns (ref, problems):
      ref[id] = {class_id, class_base, lang_n, bddl_path, bddl_para}
      problems = list of (id, reason) for ids that cannot be resolved one-to-one.
    """
    cls = {e['id']: e for e in load_classification()}
    ref, problems = {}, []
    for v in load_variants():
        vid = v['id']
        e = cls.get(vid + offset)
        if e is None:
            problems.append((vid, 'no_classification_entry')); continue
        parsed = _base_and_lang_from_name(e['name'])
        if parsed is None:
            problems.append((vid, 'classification_name_not_a_language_task')); continue
        class_base, lang_n, stem = parsed
        bddl = f'{BDDL}/{stem}_language_{lang_n}.bddl'
        if not os.path.exists(bddl):
            problems.append((vid, 'bddl_file_missing')); continue
        m = _lang_re.search(open(bddl).read())
        if not m:
            problems.append((vid, 'bddl_language_field_missing')); continue
        ref[vid] = {'class_id': vid + offset, 'class_base': class_base, 'lang_n': lang_n,
                    'bddl_path': bddl, 'bddl_para': m.group(1)}
    return ref, problems


def panel_ids():
    return sorted(int(f.split('_t')[-1][:-5]) for f in glob.glob(f'{G339}/pibcallSp_Langu_*.json'))


def g339_desc():
    out = {}
    for f in glob.glob(f'{G339}/pibcallSp_Langu_*.json'):
        pid = int(f.split('_t')[-1][:-5])
        out[pid] = json.load(open(f))['desc']
    return out


# ---- the reconstruction path under test -------------------------------------------------
def decode_choice(candidate_table, out_id):
    """Decode an archived output identifier into a command STRING.
    out_id may be an int index into candidate_table (synthetic fixtures) or already the
    chosen string (the real E-0018 artifact). Returns None for a missing output."""
    if out_id is None:
        return None
    if isinstance(out_id, bool):          # guard: bool is an int subclass
        raise TypeError('out_id must be an index or a string, not bool')
    if isinstance(out_id, int):
        return candidate_table[out_id]
    return out_id


def score_item(choice, scoring_key, true_source, recorded_output_present=True):
    """Score one DECODED choice string.
    Returns (scored_correct, true_correct, verdict);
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


def reconstruct_item(candidate_table, out_id, scoring_key, true_source,
                     expected_choice=None, recorded_output_present=True):
    """Full per-decision reconstruction: DECODE the output id against the candidate table,
    then SCORE it, then localise the first broken link. Links, in order:
      'decode'  decoded command != the independently-expected archived command
                (parser / candidate-index / item-association defect);
      'source'  scoring key != independent true source (key / source-record defect);
      'score'   decoded choice != scoring key under the exact historical rule.
    expected_choice is the independent record of the original decoded choice; pass None when
    no such record exists (as for every real E-0018 decision) -> the decode link is unverified.
    """
    if not recorded_output_present or out_id is None:
        return {'decoded': None, 'verdict': 'unresolved', 'scored_correct': None,
                'true_correct': None, 'key_correct': (scoring_key == true_source),
                'decode_verified': False, 'first_broken_link': 'missing_output'}
    decoded = decode_choice(candidate_table, out_id)
    sc, tc, verdict = score_item(decoded, scoring_key, true_source, True)
    key_correct = (scoring_key == true_source)
    decode_ok = (expected_choice is None) or (decoded == expected_choice)
    if not decode_ok:
        link = 'decode'
    elif not key_correct:
        link = 'source'
    elif sc is False:
        link = 'score'
    else:
        link = None
    return {'decoded': decoded, 'verdict': verdict, 'scored_correct': sc, 'true_correct': tc,
            'key_correct': key_correct, 'decode_verified': (expected_choice is not None),
            'first_broken_link': link}
