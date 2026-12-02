# E-0023 main reconstruction (C-0036), corrected after audit round 0.
#
# What it does (0 GPU, pure forensic re-scoring of archived E-0018 outputs):
#  1. Build an independent source reference by STABLE IDENTIFIER: variant id ->
#     task_classification.json id (= id+1) -> task name -> *_language_<n>.bddl -> (:language).
#  2. Verify, per variant id, two independent links against that reference:
#       key  link: benchmark canonical command (from the task name) == stored variant 'base';
#       text link: bddl (:language ...) paraphrase        == variant 'text' (what the selector read).
#     Count key_correct EXPLICITLY; report missing/conflicting joins separately.
#  3. Panel stratum (30 cells x 4 selectors = 120 decisions): re-score the archived choice STRING
#     under the historical rule and the corrected rule. The original decoded choice CANNOT be
#     independently verified (E-0018 saved no raw ranking / chooser response / item verdict), so
#     each panel decision's original-choice provenance is marked UNRESOLVED. verified_false_error
#     is the count FOUND under this incomplete coverage.
#  4. Held-out stratum (360 cells x 4 selectors = 1440 decisions): E-0018 never archived these
#     per-item outputs (p_canon.py computed `ph` but dumped only `pp`), so every held-out decision
#     is UNRESOLVED. Corrected held-out accuracy, its pp change, and the 95% eligibility decision
#     are UNDETERMINED. Verifying the 360 held-out KEYS bounds key-induced errors only, not
#     decode/saving/association errors (different units).
import sys, json, os
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from recon_lib import (ROOT, load_catalog, load_variants, build_reference_by_id,
                       panel_ids, g339_desc, score_item, reconstruct_item, norm, input_manifest)

OUT = f'{ROOT}/experiments/E-0023/results'
SELECTORS = ['bge-base', 'qwen2.5-7b-choice', 'minilm', 'gte-qwen2-7b']

catalog = load_catalog(); catset = set(catalog)
V = load_variants(); Vby = {v['id']: v for v in V}
ref, join_problems = build_reference_by_id(offset=1)
ref0, _ = build_reference_by_id(offset=0)
panel = panel_ids(); panelset = set(panel)
desc = g339_desc()

# Content pin of every input + the contemporaneous E-0018 run evidence (audit round 1, blocking 2).
# The full per-file lists go to results/input_manifest.json; reconstruction.json keeps a compact
# summary (counts + combined digests + the evidence links), so the join is reproducible byte-for-
# byte without the historical claims being overstated.
manifest = input_manifest()
os.makedirs(OUT, exist_ok=True)
json.dump(manifest, open(f'{OUT}/input_manifest.json', 'w'), indent=2)
ri = manifest['reconstruction_inputs']
report = {'input_manifest_summary': {
    'reconstruction_inputs': {
        'task_classification_json': ri['task_classification_json'],
        'variants_json': ri['variants_json'],
        'catalog_json': ri['catalog_json'],
        'bddl_language_files': {k: ri['bddl_language_files'][k] for k in ('count', 'combined_sha256')},
        'g339_panel_files': {k: ri['g339_panel_files'][k] for k in ('count', 'combined_sha256')},
        'selector_prediction_files': ri['selector_prediction_files'],  # the 4 files E-0018 scored
    },
    'historical_evidence': manifest['historical_evidence'],
    'not_archived': manifest['not_archived'],
    'full_manifest_file': 'results/input_manifest.json',
    'provenance_note': 'The reconstruction reproduces E-0018\'s reported panel counts from the '
        'current panel_*.json snapshot, and those files are linked to E-0018\'s own job logs '
        '(which print the same counts). The snapshot\'s byte-identity to what E-0018 scored at the '
        'time is NOT separately verifiable (no per-item file hashes were recorded then); historical '
        'claims below are qualified accordingly.'}}

# -- Identity / uniqueness guards (blocking 3) --------------------------------------------------
ids = [v['id'] for v in V]
report['identity'] = {
    'n_variants': len(V),
    'n_selectors': len(SELECTORS),
    'variant_ids_unique': len(set(ids)) == len(ids),
    'n_panel': len(panel),
    'n_heldout': len(V) - len(panel),
    'panel_ids_subset_of_variants': all(p in Vby for p in panel),
    'resolved_to_exact_task': len(ref),
    'unresolved_joins': [{'id': i, 'reason': r} for i, r in join_problems],
}

# -- Scoring-key verification per STABLE identifier (blocking 3; count fix from non-blocking) ----
key_checks = []
counts = {'identity_confirmed': 0, 'key_mismatch': 0, 'text_mismatch': 0,
          'both_mismatch': 0, 'unresolved_identity': 0}
for v in V:
    r = ref.get(v['id'])
    row = {'id': v['id'], 'stored_base': v['base']}
    if r is None:
        counts['unresolved_identity'] += 1
        row['status'] = 'unresolved_identity'
        key_checks.append(row); continue
    key_ok = (r['class_base'] == v['base'])
    text_ok = (norm(r['bddl_para']) == norm(v['text']))
    row.update({'true_source': r['class_base'], 'class_id': r['class_id'], 'lang_n': r['lang_n'],
                'key_link_ok': key_ok, 'text_link_ok': text_ok})
    if key_ok and text_ok:
        counts['identity_confirmed'] += 1; row['status'] = 'identity_confirmed'
    elif (not key_ok) and (not text_ok):
        counts['both_mismatch'] += 1; row['status'] = 'BOTH_MISMATCH'
    elif not key_ok:
        counts['key_mismatch'] += 1; row['status'] = 'KEY_MISMATCH'
    else:
        counts['text_mismatch'] += 1; row['status'] = 'TEXT_MISMATCH'
    key_checks.append(row)
report['key_verification'] = counts   # counted explicitly from labels, never by subtraction

# -- Panel text provenance: variant['text'] == g339 instruction actually rolled out -------------
panel_text_match = sum(1 for p in panel if Vby[p]['text'].strip() == desc[p].strip())
report['panel_text_matches_g339_desc'] = f'{panel_text_match}/{len(panel)}'

# -- id-offset established as a fact (blocking 3: not merely "consistent with base counts") ------
def _base_matches(rr):
    return sum(1 for v in V if rr.get(v['id']) and rr[v['id']]['class_base'] == v['base'])
report['id_offset'] = {
    'base_from_name_matches_at_id_plus_1': f'{_base_matches(ref)}/{len(V)}',
    'base_from_name_matches_at_id': f'{_base_matches(ref0)}/{len(V)}',
    'note': 'Variant id maps to task_classification.json id = variant id + 1. The +1 join resolves '
            'the base command from the benchmark task name for every variant, versus fewer without '
            'it, so the offset is established, not merely consistent with repeated base counts. It '
            'is score-preserving: E-0018 pairs text and base within one variant row (both verified '
            'here) and joins the panel by the project g339 ids; it never indexes task_classification.'}

# -- Panel reconstruction per selector (blocking 1: evidence for BOTH grades, else unresolved) ---
# For every panel decision E-0018 archived only the final choice STRING -- no raw ranking, chooser
# response, candidate index, or item verdict. So the INDEPENDENT original choice is absent
# (original_choice=None) and the VERIFIED verdict is 'unresolved' for all 120 decisions; no
# verified false error can be counted. We still report (a) the HISTORICAL grade (saved string vs
# the E-0018 key), which reproduces E-0018's panel counts, and (b) a SEPARATE saved-string-flip
# count (same saved string graded under the key vs the independently rebuilt true source) -- a
# key-level quantity that CANNOT see a decode/saving defect, so it is not a false-error count.
per_item = []
by_selector = {}
for sel in SELECTORS:
    choices = json.load(open(f'{ROOT}/experiments/E-0018/panel_{sel}.json'))
    got = {int(k) for k in choices}
    agg = {'verified_agree_correct': 0, 'verified_agree_wrong': 0, 'verified_false_error': 0,
           'verified_false_credit': 0, 'verified_unresolved': 0, 'invalid_choice': 0,
           'historical_correct': 0, 'saved_string_correct_vs_true_source': 0,
           'saved_string_flips': 0, 'original_choice_provenance_unresolved': 0,
           'covers_panel_exactly': (got == panelset),
           'missing_panel_ids': sorted(panelset - got),
           'extra_ids': sorted(got - panelset)}
    for sid, saved in choices.items():
        pid = int(sid); v = Vby[pid]; r = ref.get(pid)
        true_source = r['class_base'] if r else None
        key = v['base']
        if saved not in catset:
            agg['invalid_choice'] += 1
        res = reconstruct_item(catalog, saved, key, true_source, original_choice=None,
                               recorded_output_present=(saved is not None))
        agg['verified_' + res['verdict']] += 1          # every panel decision -> verified_unresolved
        agg['original_choice_provenance_unresolved'] += 1
        if res['historical_correct']:
            agg['historical_correct'] += 1              # reproduces E-0018's scoring of the string
        if res['decoded'] == true_source:
            agg['saved_string_correct_vs_true_source'] += 1
        if res['saved_string_flip']:
            agg['saved_string_flips'] += 1              # retained separate count (blocking 1)
        per_item.append({'selector': sel, 'id': pid, 'stratum': 'board_panel',
                         'saved_choice': saved, 'scoring_key': key, 'true_source': true_source,
                         'historical_correct': res['historical_correct'],
                         'saved_string_correct_vs_true_source': (res['decoded'] == true_source),
                         'saved_string_flip': res['saved_string_flip'],
                         'corrected_correct': res['corrected_correct'],  # None: no independent choice
                         'verdict': res['verdict'], 'key_correct': res['key_correct'],
                         'original_choice_provenance': 'unresolved:no_raw_ranking_or_verdict_archived'})
    n = len(choices)
    agg['n'] = n
    agg['panel_accuracy_historical'] = f"{agg['historical_correct']}/{n}"
    agg['panel_saved_string_accuracy_vs_true_source'] = f"{agg['saved_string_correct_vs_true_source']}/{n}"
    agg['verified_false_error'] = agg['verified_false_error']  # 0 by construction (all unresolved)
    by_selector[sel] = agg

# -- Held-out stratum (blocking 2: no decision-level bound; undetermined corrected metrics) ------
heldout_ids = sorted(set(Vby) - panelset)
heldout_key_bad = [r['id'] for r in key_checks
                   if r['id'] not in panelset and r['status'] != 'identity_confirmed']
heldout_keys_ok = sum(1 for r in key_checks
                      if r['id'] not in panelset and r['status'] == 'identity_confirmed')
report['heldout'] = {
    'n_variants': len(heldout_ids),
    'decisions_per_selector': len(heldout_ids),
    'total_heldout_decisions': len(heldout_ids) * len(SELECTORS),
    'archived_per_item_outputs': 0,
    'unresolved_decisions_per_selector': {s: len(heldout_ids) for s in SELECTORS},
    'total_unresolved_decisions': len(heldout_ids) * len(SELECTORS),
    'reason_unresolved': 'E-0018 (rt_gate/analysis/p_canon.py line 50) saved only the 30 board-'
        'panel choices (panel_*.json); the 360 held-out per-item choices were computed (line 44, '
        'the ph array) but never written, so no held-out decision can be re-scored or decoded. A '
        'held-out false error can be neither confirmed nor excluded.',
    'heldout_keys_identity_confirmed': heldout_keys_ok,
    'heldout_key_or_identity_problems': heldout_key_bad,
    'corrected_heldout_accuracy': 'undetermined',
    'heldout_accuracy_change_pp': 'undetermined',
    'eligibility_95_decision_change': 'undetermined',
    'note': 'Verifying the 360 held-out KEYS bounds only KEY-induced errors; it cannot bound errors '
            'from candidate decoding, prediction saving, or item association, which are counted in '
            'different units (a four-selector decision count, not a variant count). verified_false_'
            'error_count is the number FOUND under incomplete coverage, not a proof that none exist.'}

# -- Primary metric and coverage ----------------------------------------------------------------
# verified_false_error_count counts only VERIFIED false errors (both grades present). On the panel
# the independent original choice is absent, so this is 0 by construction, not by demonstration.
total_false_error = sum(by_selector[s]['verified_false_error'] for s in SELECTORS)
total_false_credit = sum(by_selector[s]['verified_false_credit'] for s in SELECTORS)
total_unresolved = sum(by_selector[s]['verified_unresolved'] for s in SELECTORS)
total_saved_string_flips = sum(by_selector[s]['saved_string_flips'] for s in SELECTORS)
report['by_selector'] = by_selector
report['verified_false_error_count'] = total_false_error
report['verified_false_credit_count'] = total_false_credit
report['panel_verified_unresolved_count'] = total_unresolved
# Separate, key-level quantity (NOT a verified-false-error count): same saved string re-graded
# under the E-0018 key vs the independently rebuilt true source. Zero here because every key is
# verified correct; it cannot catch a decode/saving defect (see fixture 2 in sanity.py).
report['panel_saved_string_flip_count'] = total_saved_string_flips
report['coverage'] = {
    'total_decisions': len(V) * len(SELECTORS),
    'panel_decisions_saved_string_present': len(panel) * len(SELECTORS),
    'panel_decisions_independently_decoded': 0,
    'original_choices_independently_verified': 0,           # of all 1560, incl. the 120 with strings
    'heldout_decisions_with_any_archived_output': 0,
    'heldout_decisions_unresolved': len(heldout_ids) * len(SELECTORS),
    'panel_verified_unresolved': total_unresolved,          # all 120 (no independent original choice)
    'panel_saved_string_flips': total_saved_string_flips,   # separate key-level count, = 0
    'completeness': 'incomplete',
    'prereg_outcome_row': 'Incomplete reconstruction with zero verified false errors',
    'claim_status': 'C-0036 remains hypothesized (prereg decision rule, incomplete-coverage row): '
                    'zero verified false errors were found, but no original choice could be '
                    'independently verified (E-0018 archived no raw ranking / chooser response / '
                    'item verdict), so error inflation is neither demonstrated nor excluded.'}

# -- Write raw outputs --------------------------------------------------------------------------
os.makedirs(OUT, exist_ok=True)
# metrics.json for the engine's prediction-vs-result chart (group name as in the predictions block)
json.dump({'verified_false_error_count': {'reconstruction': [total_false_error]}},
          open(f'{OUT}/metrics.json', 'w'), indent=2)
json.dump(report, open(f'{OUT}/reconstruction.json', 'w'), indent=2)
json.dump(key_checks, open(f'{OUT}/key_verification.json', 'w'), indent=2)
json.dump(per_item, open(f'{OUT}/panel_per_item.json', 'w'), indent=2)

with open(f'{OUT}/summary.txt', 'w') as f:
    f.write('E-0023 reconstruction of historical E-0018 selector scores (corrected after audit 1)\n')
    f.write('=' * 78 + '\n')
    f.write(f"variants={len(V)}  panel={len(panel)}  heldout={len(heldout_ids)}  "
            f"selectors={len(SELECTORS)}  total_decisions={len(V) * len(SELECTORS)}\n\n")
    f.write("Scoring-key / identity verification per stable id (variant id -> classification id+1 "
            "-> bddl):\n")
    for k, vv in counts.items():
        f.write(f"  {k:22s} {vv}\n")
    f.write(f"  panel text == g339 benchmark desc: {panel_text_match}/{len(panel)}\n")
    f.write(f"  id offset: base matches at id+1 {report['id_offset']['base_from_name_matches_at_id_plus_1']}, "
            f"at id {report['id_offset']['base_from_name_matches_at_id']}\n\n")
    f.write("Panel stratum (120 decisions; VERIFIED verdict = unresolved for ALL -- E-0018 saved no\n"
            "independent original choice, so a verified false error cannot be confirmed OR excluded):\n")
    for sel in SELECTORS:
        a = by_selector[sel]
        f.write(f"  {sel:20s} hist-key {a['panel_accuracy_historical']:>6s}  "
                f"true-src {a['panel_saved_string_accuracy_vs_true_source']:>6s}  "
                f"saved_string_flips={a['saved_string_flips']}  "
                f"verified_false_error={a['verified_false_error']} "
                f"verified_unresolved={a['verified_unresolved']} "
                f"invalid={a['invalid_choice']} covers_exactly={a['covers_panel_exactly']}\n")
    f.write(f"\n  TOTAL verified_false_error_count = {total_false_error} "
            f"(0 by construction: no independent original choice to verify against)\n")
    f.write(f"  TOTAL verified_false_credit_count = {total_false_credit}\n")
    f.write(f"  TOTAL panel verified_unresolved = {total_unresolved}/120\n")
    f.write(f"  panel saved-string flips under key vs true source (SEPARATE key-level count) = "
            f"{total_saved_string_flips}/120\n")
    f.write("  NOTE: all 1560 original choices (incl. the 120 with saved strings) are "
            "independently UNVERIFIED.\n\n")
    f.write("Held-out stratum (1440 decisions): per-item outputs never archived by E-0018 -> ALL "
            "unresolved.\n")
    f.write(f"  held-out keys identity-confirmed: {heldout_keys_ok}/{len(heldout_ids)}  "
            f"(bounds key-induced errors only, NOT decode/saving/association errors)\n")
    f.write("  corrected held-out accuracy / pp change / 95% eligibility decision: UNDETERMINED\n\n")
    f.write(f"OUTCOME: {report['coverage']['prereg_outcome_row']} -> {report['coverage']['claim_status']}\n")

print(open(f'{OUT}/summary.txt').read())
print('verified_false_error_count =', total_false_error,
      '| completeness =', report['coverage']['completeness'])
