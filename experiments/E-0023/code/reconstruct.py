# E-0023 main reconstruction (C-0036).
# 1. Build an independent source-command reference from the LIBERO-Plus bddl files.
# 2. Verify the E-0018 scoring key (variant['base']) against it for all 390 variants.
# 3. For the 30 board-panel variants (the only stratum with archived per-item selector
#    outputs: experiments/E-0018/panel_*.json), reproduce the historical verdict and
#    count verified false errors / false credits per selector.
# 4. For the 360 held-out variants, record that per-item selector outputs were never
#    archived by E-0018 -> individual verdicts are unresolved; report the affected count.
import sys, json, os
sys.path.insert(0, __file__.rsplit('/', 1)[0])
from recon_lib import (ROOT, load_catalog, load_variants, build_bddl_reference,
                       panel_ids, g339_desc, classification_language, score_item, norm)

OUT = f'{ROOT}/experiments/E-0023/results'
SELECTORS = ['bge-base', 'qwen2.5-7b-choice', 'minilm', 'gte-qwen2-7b']

cat = load_catalog(); catset = set(cat)
V = load_variants(); Vby = {v['id']: v for v in V}
ref, conflicts = build_bddl_reference()
panel = set(panel_ids())
desc = g339_desc()
clang = classification_language()

report = {'n_variants': len(V), 'n_panel': len(panel), 'n_heldout': len(V) - len(panel)}

# -- Step 2: verify the scoring key for every variant against the independent bddl reference ----
key_checks = []
key_ok = key_missing_ref = key_mismatch = 0
for v in V:
    k = norm(v['text'])
    true_source = ref.get(k)
    row = {'id': v['id'], 'stored_base': v['base'], 'bddl_true_source': true_source,
           'in_panel': v['id'] in panel}
    if true_source is None:
        key_missing_ref += 1; row['status'] = 'no_independent_reference'
    elif true_source == v['base']:
        key_ok += 1; row['status'] = 'key_correct'
    else:
        key_mismatch += 1; row['status'] = 'KEY_MISMATCH'
    key_checks.append(row)
report['key_verification'] = {'key_correct': key_ok, 'key_mismatch': key_mismatch,
                              'no_independent_reference': key_missing_ref,
                              'bddl_base_conflicts': len(conflicts)}

# -- Panel text provenance: variant['text'] == benchmark instruction actually rolled out -------
panel_text_match = sum(1 for p in panel if Vby[p]['text'].strip() == desc[p].strip())
report['panel_text_matches_g339_desc'] = f'{panel_text_match}/{len(panel)}'

# -- Descriptive note: variant/g339 task-id numbering vs task_classification.json id -----------
# task_classification.json indexes the same paraphrases one higher (variant id = classification
# id - 1). This is a numbering-convention difference, not a scoring defect: E-0018 only ever
# pairs text and base from the SAME row, and joins the panel by the project's own g339 ids.
same_id = sum(1 for v in V if clang.get(v['id']) == v['base'])
plus1_id = sum(1 for v in V if clang.get(v['id'] + 1) == v['base'])
report['id_numbering'] = {
    'variant_base==classification_base[id]': f'{same_id}/{len(V)}',
    'variant_base==classification_base[id+1]': f'{plus1_id}/{len(V)}',
    'note': 'variant/g339 task id = task_classification.json id - 1 (numbering offset, '
            'score-preserving: bddl confirms the stored base is correct for every row)'}

# -- Step 3: panel reconstruction per selector --------------------------------------------------
per_item = []
by_selector = {}
for sel in SELECTORS:
    choices = json.load(open(f'{ROOT}/experiments/E-0018/panel_{sel}.json'))
    agg = {'agree_correct': 0, 'agree_wrong': 0, 'false_error': 0, 'false_credit': 0,
           'unresolved': 0, 'invalid_choice': 0, 'scored_correct': 0}
    for sid, choice in choices.items():
        pid = int(sid); v = Vby[pid]
        true_source = ref.get(norm(v['text']))
        present = choice is not None
        if choice not in catset:
            agg['invalid_choice'] += 1
        sc, tc, verdict = score_item(choice, v['base'], true_source, present and true_source is not None)
        agg[verdict] += 1
        if sc:
            agg['scored_correct'] += 1
        per_item.append({'selector': sel, 'id': pid, 'stratum': 'board_panel',
                         'choice': choice, 'scoring_key': v['base'],
                         'true_source': true_source, 'scored_correct': sc,
                         'true_correct': tc, 'verdict': verdict})
    agg['n'] = len(choices)
    agg['panel_accuracy'] = f"{agg['scored_correct']}/{len(choices)}"
    by_selector[sel] = agg

# -- Step 4: held-out stratum (no archived per-item output) -------------------------------------
heldout_ids = sorted(set(Vby) - panel)
heldout_key_mismatch = [r['id'] for r in key_checks if (not r['in_panel']) and r['status'] == 'KEY_MISMATCH']
report['heldout'] = {
    'n': len(heldout_ids),
    'archived_per_item_outputs': 0,
    'reason_unresolved': 'E-0018 (rt_gate/analysis/p_canon.py) dumped only the 30 board-panel '
                         'choices (panel_*.json); the 360 held-out per-item selector choices '
                         'were never saved, so individual held-out verdicts cannot be reconstructed.',
    'key_verified_correct': len(heldout_ids) - len(heldout_key_mismatch),
    'key_mismatch_ids': heldout_key_mismatch,
    'max_possible_false_errors_given_keys': len(heldout_key_mismatch)}

# -- Primary metric -----------------------------------------------------------------------------
total_false_error = sum(by_selector[s]['false_error'] for s in SELECTORS)
total_false_credit = sum(by_selector[s]['false_credit'] for s in SELECTORS)
report['by_selector'] = by_selector
report['verified_false_error_count'] = total_false_error
report['verified_false_credit_count'] = total_false_credit

# metrics.json for the engine's prediction-vs-result chart (group names as in the predictions block)
os.makedirs(OUT, exist_ok=True)
json.dump({'verified_false_error_count': {'reconstruction': [total_false_error]}},
          open(f'{OUT}/metrics.json', 'w'), indent=2)
json.dump(report, open(f'{OUT}/reconstruction.json', 'w'), indent=2)
json.dump(key_checks, open(f'{OUT}/key_verification.json', 'w'), indent=2)
json.dump(per_item, open(f'{OUT}/panel_per_item.json', 'w'), indent=2)

# human-readable summary
with open(f'{OUT}/summary.txt', 'w') as f:
    f.write('E-0023 reconstruction of historical E-0018 selector scores\n')
    f.write('=' * 60 + '\n')
    f.write(f"variants={report['n_variants']}  panel={report['n_panel']}  heldout={report['n_heldout']}\n\n")
    f.write(f"Scoring-key check vs independent bddl reference:\n")
    f.write(f"  key_correct={key_ok}  key_mismatch={key_mismatch}  no_ref={key_missing_ref}\n")
    f.write(f"  panel text == g339 benchmark desc: {panel_text_match}/{len(panel)}\n\n")
    f.write('Panel reconstruction (archived per-item outputs):\n')
    for sel in SELECTORS:
        a = by_selector[sel]
        f.write(f"  {sel:20s} acc {a['panel_accuracy']:>6s}  false_error={a['false_error']} "
                f"false_credit={a['false_credit']} unresolved={a['unresolved']} invalid={a['invalid_choice']}\n")
    f.write(f"\n  TOTAL verified_false_error_count = {total_false_error}\n")
    f.write(f"  TOTAL verified_false_credit_count = {total_false_credit}\n\n")
    f.write('Held-out (360): per-item selector outputs never archived by E-0018 -> unresolved.\n')
    f.write(f"  key verified correct for {report['heldout']['key_verified_correct']}/{len(heldout_ids)} held-out rows; "
            f"key mismatches: {heldout_key_mismatch}\n")

print(open(f'{OUT}/summary.txt').read())
print('verified_false_error_count =', total_false_error)
