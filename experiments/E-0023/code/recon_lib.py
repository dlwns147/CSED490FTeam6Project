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
# A verified discrepancy needs TWO INDEPENDENT pieces of evidence (audit round 1, blocking 1):
#   HISTORICAL GRADE : from the DOCUMENTED HISTORICAL RECORD -- the archived output decoded and
#                      compared to the key E-0018 actually used:
#                          historical_correct = (decoded_stored == scoring_key)   [exact match]
#   CORRECTED GRADE  : from the INDEPENDENTLY DECODED ORIGINAL CHOICE -- a SEPARATE record of what
#                      the selector actually picked (a raw ranking, chooser response, or saved
#                      item verdict), compared to the independently reconstructed source command:
#                          corrected_correct  = (original_choice == true_source)
# A VERIFIED FALSE ERROR is a decision graded wrong historically (historical_correct False) whose
# INDEPENDENT original choice decodes to the true source (corrected_correct True): a correct pick
# scored wrong because a record (key, candidate index, or saved prediction) was defective.
# Counting a verified false error REQUIRES BOTH grades; a corrupt candidate index that is scored
# wrong is a false error only once an independent original choice shows the pick was right.
#
# IMPORTANT (coverage honesty): the corrected grade needs that independent original-choice record.
# E-0018 archived none -- only the final choice STRING for the 30 panel cells -- so for every real
# decision the original choice is UNVERIFIED and the verified verdict is 'unresolved'. Grading the
# same saved string under the two keys is a SEPARATE, key-level quantity (saved_string_flip): it
# catches KEY defects but, by construction, cannot catch a decode/saving defect that changes the
# original choice without changing the saved string, so it must not be read as a false-error count.
# The scorer's decode + false-error path is validated only on synthetic fixtures (sanity.py).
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


def _entry(p):
    """Content pin for one file: repo-relative path (where possible), sha256, size."""
    return {'path': os.path.relpath(p, ROOT) if p.startswith(ROOT) else p,
            'sha256': sha256(p), 'bytes': os.path.getsize(p)}


def _dir_manifest(paths):
    """Pin a directory of many files by CONTENT, not just by count: sorted per-file entries and a
    combined sha256 over their 'basename:sha256' lines. Returns {count, combined_sha256, files}."""
    entries = [_entry(p) for p in sorted(paths)]
    combined = hashlib.sha256()
    for e in entries:
        combined.update((os.path.basename(e['path']) + ':' + e['sha256'] + '\n').encode())
    return {'count': len(entries), 'combined_sha256': combined.hexdigest(), 'files': entries}


def input_manifest():
    """Full content pin of EVERY input this reconstruction reads (audit round 1, blocking 2),
    the contemporaneous E-0018 run evidence the historical totals come from, and an explicit list
    of the historical inputs that were NEVER archived (so the historical link is unverifiable
    there). Returns a dict; large per-file lists are included so the join is reproducible
    byte-for-byte. The previous version hashed only 3 JSON files and merely COUNTED the task
    definitions / rollout dumps, and OMITTED the 4 selector prediction files -- all fixed here."""
    sel_files = glob.glob(f'{ROOT}/experiments/E-0018/panel_*.json')
    e18_logs = glob.glob(f'{ROOT}/experiments/E-0018/results/jobs/*_p_canon.log')
    evaluator = f'{ROOT}/rt_gate/analysis/p_canon.py'
    e18_jobs = f'{ROOT}/experiments/E-0018/results/jobs.jsonl'
    return {
        'reconstruction_inputs': {
            'task_classification_json': _entry(CLASSIFICATION),
            'variants_json': _entry(f'{ROOT}/rt_gate/spatial_language_variants.json'),
            'catalog_json': _entry(f'{ROOT}/baselines/data/spatial_instructions.json'),
            'bddl_language_files': _dir_manifest(glob.glob(BDDL + '/*_language_*.bddl')),
            'g339_panel_files': _dir_manifest(glob.glob(f'{G339}/pibcallSp_Langu_*.json')),
            # The four selector prediction files E-0018 scored -- the reconstruction's core input,
            # omitted from the round-0 pin:
            'selector_prediction_files': [_entry(p) for p in sorted(sel_files)],
        },
        'historical_evidence': {   # ties the reconstruction to E-0018's own run where it can
            'original_evaluator': _entry(evaluator),
            'e0018_jobs_jsonl': _entry(e18_jobs),
            'e0018_job_logs': [_entry(p) for p in sorted(e18_logs)],
            'note': 'The four panel_*.json files were written by rt_gate/analysis/p_canon.py '
                    '(line 50) during the E-0018 jobs logged above; those logs print the panel '
                    'counts (bge-base 24/30, Qwen2.5-7B 22/30, all-MiniLM-L6-v2 22/30, '
                    'gte-Qwen2-7B 14/30) and held-out accuracies this reconstruction reproduces. '
                    'This links the current panel_*.json snapshot to E-0018\'s run, but does not '
                    'prove byte-identity: the logs record counts, not per-item file hashes.',
        },
        'not_archived': {   # historical inputs never saved -> the original choice is unverifiable
            'heldout_per_item_choices': 'p_canon.py computed the held-out predictions (ph, line '
                '44) but never wrote them (360 variants x 4 selectors = 1440 decisions).',
            'raw_rankings_chooser_responses_item_verdicts': 'never written for ANY cell (panel or '
                'held-out); only the final chosen-command STRING was dumped for the 30 panel '
                'cells, so no saved string can be independently confirmed to reproduce the '
                'original decoded choice.',
        },
        'panel_identifiers': panel_ids(),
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


def score_item(decoded_stored, original_choice, scoring_key, true_source):
    """Grade one decision from its two independent pieces of evidence.
    `decoded_stored`   : the documented historical record (archived output, already decoded).
    `original_choice`  : the INDEPENDENTLY decoded original choice, or None when no such record
                         exists (every real E-0018 decision) -> the corrected grade is unknown.
    Returns (historical_correct, corrected_correct, verdict). A VERIFIED verdict
    {agree_correct, agree_wrong, false_error, false_credit} needs BOTH grades; otherwise the
    verified verdict is 'unresolved' (historical_correct is still reported when available)."""
    if decoded_stored is None:
        return (None, None, 'unresolved')
    historical_correct = (decoded_stored == scoring_key)
    if original_choice is None:                      # no independent evidence -> cannot verify
        return (historical_correct, None, 'unresolved')
    corrected_correct = (original_choice == true_source)
    if historical_correct and corrected_correct:
        v = 'agree_correct'
    elif (not historical_correct) and (not corrected_correct):
        v = 'agree_wrong'
    elif (not historical_correct) and corrected_correct:
        v = 'false_error'
    else:
        v = 'false_credit'
    return (historical_correct, corrected_correct, v)


def reconstruct_item(candidate_table, out_id, scoring_key, true_source,
                     original_choice=None, recorded_output_present=True):
    """Full per-decision reconstruction. DECODE the archived output id (the documented historical
    record) against the candidate table, grade it with score_item(), then localise the first
    broken link. `original_choice` is the INDEPENDENT record of what the selector actually picked;
    pass None when no such record exists (every real E-0018 decision) -> the corrected grade is
    unknown and the verified verdict is 'unresolved'. Links, in order:
      'decode'  the documented record decodes to a command != the independent original choice
                (parser / candidate-index / item-association defect);
      'source'  scoring key != independent true source (key / source-record defect);
      'score'   decoded stored choice != scoring key under the exact historical rule.
    Also returns `saved_string_flip`: whether re-grading the SAME saved string under the scoring
    key vs the true source changes its correctness. That is a key-level, provenance-free quantity,
    counted SEPARATELY from verified false errors (it cannot see a decode/saving defect).
    """
    if not recorded_output_present or out_id is None:
        return {'decoded': None, 'verdict': 'unresolved', 'historical_correct': None,
                'corrected_correct': None, 'key_correct': (scoring_key == true_source),
                'saved_string_flip': None, 'original_choice_present': original_choice is not None,
                'first_broken_link': 'missing_output'}
    decoded = decode_choice(candidate_table, out_id)
    hist, corr, verdict = score_item(decoded, original_choice, scoring_key, true_source)
    key_correct = (scoring_key == true_source)
    saved_string_flip = ((decoded == scoring_key) != (decoded == true_source))
    decode_ok = (original_choice is None) or (decoded == original_choice)
    if not decode_ok:
        link = 'decode'
    elif not key_correct:
        link = 'source'
    elif hist is False:
        link = 'score'
    else:
        link = None
    return {'decoded': decoded, 'verdict': verdict, 'historical_correct': hist,
            'corrected_correct': corr, 'key_correct': key_correct,
            'saved_string_flip': saved_string_flip,
            'original_choice_present': original_choice is not None,
            'first_broken_link': link}
