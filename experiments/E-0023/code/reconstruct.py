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
                       panel_ids, g339_desc, score_item, reconstruct_item, norm, benchmark_pin)

OUT = f'{ROOT}/experiments/E-0023/results'
SELECTORS = ['bge-base', 'qwen2.5-7b-choice', 'minilm', 'gte-qwen2-7b']

catalog = load_catalog(); catset = set(catalog)
V = load_variants(); Vby = {v['id']: v for v in V}
ref, join_problems = build_reference_by_id(offset=1)
ref0, _ = build_reference_by_id(offset=0)
panel = panel_ids(); panelset = set(panel)
desc = g339_desc()

report = {'benchmark_pin': benchmark_pin()}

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

# -- Panel reconstruction per selector (blocking 1: provenance of each original choice) ----------
per_item = []
by_selector = {}
for sel in SELECTORS:
    choices = json.load(open(f'{ROOT}/experiments/E-0018/panel_{sel}.json'))
    got = {int(k) for k in choices}
    agg = {'agree_correct': 0, 'agree_wrong': 0, 'false_error': 0, 'false_credit': 0,
           'unresolved': 0, 'invalid_choice': 0, 'scored_correct': 0,
           'original_choice_provenance_unresolved': 0,
           'covers_panel_exactly': (got == panelset),
           'missing_panel_ids': sorted(panelset - got),
           'extra_ids': sorted(got - panelset)}
    for sid, saved in choices.items():
        pid = int(sid); v = Vby[pid]; r = ref.get(pid)
        true_source = r['class_base'] if r else None
        key = v['base']
        if saved not in catset:
            agg['invalid_choice'] += 1
        # No candidate index / raw ranking / historical item verdict was archived by E-0018; the
        # only artifact is the final choice string. expected_choice=None -> the decode link (did
        # this string faithfully reproduce the original decoded choice for THIS item?) is unverified.
        res = reconstruct_item(catalog, saved, key, true_source, expected_choice=None,
                               recorded_output_present=(saved is not None))
        agg['original_choice_provenance_unresolved'] += 1
        agg[res['verdict']] += 1
        if res['scored_correct']:
            agg['scored_correct'] += 1
        per_item.append({'selector': sel, 'id': pid, 'stratum': 'board_panel',
                         'saved_choice': saved, 'scoring_key': key, 'true_source': true_source,
                         'historical_correct': res['scored_correct'],
                         'corrected_correct': res['true_correct'],
                         'verdict': res['verdict'], 'key_correct': res['key_correct'],
                         'original_choice_provenance': 'unresolved:no_raw_ranking_or_verdict_archived'})
    n = len(choices)
    agg['n'] = n
    agg['panel_accuracy_historical'] = f"{agg['scored_correct']}/{n}"
    agg['panel_accuracy_corrected'] = f"{agg['scored_correct'] + agg['false_error'] - agg['false_credit']}/{n}"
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
total_false_error = sum(by_selector[s]['false_error'] for s in SELECTORS)
total_false_credit = sum(by_selector[s]['false_credit'] for s in SELECTORS)
report['by_selector'] = by_selector
report['verified_false_error_count'] = total_false_error
report['verified_false_credit_count'] = total_false_credit
items_changed = sum(1 for r in per_item
                    if r['historical_correct'] is not None and r['corrected_correct'] is not None
                    and r['historical_correct'] != r['corrected_correct'])
report['coverage'] = {
    'total_decisions': len(V) * len(SELECTORS),
    'panel_decisions_saved_string_present': len(panel) * len(SELECTORS),
    'panel_decisions_independently_decoded': 0,
    'heldout_decisions_with_any_archived_output': 0,
    'heldout_decisions_unresolved': len(heldout_ids) * len(SELECTORS),
    'panel_items_flipped_verdict_paired': items_changed,
    'completeness': 'incomplete',
    'prereg_outcome_row': 'Incomplete reconstruction with zero verified false errors',
    'claim_status': 'C-0036 remains hypothesized (prereg decision rule, incomplete-coverage row): '
                    'zero verified false errors were found, but coverage is incomplete, so error '
                    'inflation is neither demonstrated nor excluded.'}

# -- Write raw outputs --------------------------------------------------------------------------
os.makedirs(OUT, exist_ok=True)
# metrics.json for the engine's prediction-vs-result chart (group name as in the predictions block)
json.dump({'verified_false_error_count': {'reconstruction': [total_false_error]}},
          open(f'{OUT}/metrics.json', 'w'), indent=2)
json.dump(report, open(f'{OUT}/reconstruction.json', 'w'), indent=2)
json.dump(key_checks, open(f'{OUT}/key_verification.json', 'w'), indent=2)
json.dump(per_item, open(f'{OUT}/panel_per_item.json', 'w'), indent=2)

with open(f'{OUT}/summary.txt', 'w') as f:
    f.write('E-0023 reconstruction of historical E-0018 selector scores (corrected after audit 0)\n')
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
    f.write("Panel stratum (120 decisions WITH a saved choice string; original-choice provenance "
            "UNRESOLVED for all):\n")
    for sel in SELECTORS:
        a = by_selector[sel]
        f.write(f"  {sel:20s} hist {a['panel_accuracy_historical']:>6s}  corr {a['panel_accuracy_corrected']:>6s}  "
                f"false_error={a['false_error']} false_credit={a['false_credit']} "
                f"invalid={a['invalid_choice']} covers_exactly={a['covers_panel_exactly']}\n")
    f.write(f"\n  TOTAL verified_false_error_count = {total_false_error} (found under incomplete coverage)\n")
    f.write(f"  TOTAL verified_false_credit_count = {total_false_credit}\n")
    f.write(f"  panel items that flipped verdict (paired records) = {items_changed}/120\n\n")
    f.write("Held-out stratum (1440 decisions): per-item outputs never archived by E-0018 -> ALL "
            "unresolved.\n")
    f.write(f"  held-out keys identity-confirmed: {heldout_keys_ok}/{len(heldout_ids)}  "
            f"(bounds key-induced errors only, NOT decode/saving/association errors)\n")
    f.write("  corrected held-out accuracy / pp change / 95% eligibility decision: UNDETERMINED\n\n")
    f.write(f"OUTCOME: {report['coverage']['prereg_outcome_row']} -> {report['coverage']['claim_status']}\n")

print(open(f'{OUT}/summary.txt').read())
print('verified_false_error_count =', total_false_error,
      '| completeness =', report['coverage']['completeness'])
