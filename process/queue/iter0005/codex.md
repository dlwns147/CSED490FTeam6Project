I reviewed all five threads against the queue state and claim ledger. Four experiments are marked running, and the queue records no results awaiting analysis. [OBS:STATE.yaml] I would give high priority to the selector-record audit, which could correct several language comparisons at once, and to verifying the starting poses needed to isolate the effect of arm pose on placement success. [INFER]

```queue
threads:
  - id: main
    priority: normal
    action: keep
    reason: "Three experiments already cover whether the object name steers the gripper after motion starts, which comparison policies lift and place the named object, and whether steering weakens outside the expert's training examples. [OBS:HISTORY.md]"
  - id: T01
    priority: high
    action: keep
    reason: "Checking which starting poses were recorded is a low-cost step toward comparing the same scenes from nominal and perturbed starts, which can show whether the pose change contributes to the deployed policy's placement failures. [INFER]"
  - id: T02
    priority: normal
    action: keep
    reason: "Blinded readers can mark which robot commands fit each paraphrase while the record audit runs, and verified answer keys can then be used to score how often readers uniquely recover the intended command. [INFER]"
  - id: T03
    priority: high
    action: keep
    reason: "Reconstructing the saved choices and intended commands uses no accelerator or Raspberry Pi time and can reveal scoring errors that would affect both the reported selector accuracy and the planned comparison with human readers. [INFER]"
  - id: T04
    priority: low
    action: keep
    reason: "The planned π0.5 teacher run offers a low-cost way to check whether the two policies fail on the same perturbed starts, while the paired nominal-versus-perturbed comparison has higher priority because it can establish whether the pose change itself affects placement. [INFER]"
```