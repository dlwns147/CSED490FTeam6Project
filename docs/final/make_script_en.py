"""English spoken script (slides 1-12) for the 6-minute talk, written to script_en.docx.
Same content as make_script_ko.py.

Usage: <python with python-docx> make_script_en.py
"""
from docx import Document
from docx.shared import Pt, RGBColor

SLIDES = [
    ("1. Title", "10 s", [
        "Hi, we're Team 6. We built a robot policy that runs in real time on a Raspberry Pi.",
        "We're running a small policy on a Raspberry Pi 5 with a Hailo-8L NPU, and we compare it with big robot models, VLAs.",
    ]),
    ("2. Problem: VLAs are too slow on a Raspberry Pi", "40 s", [
        "Let's start with the problem. The chart at the top shows how long one decision takes on the Pi.",
        "The big model doesn't even fit on the Pi, and the ones that do fit take a long time to decide.",
        "So if the object moves, by the time the model decides, the object's already somewhere else.",
        "The frames below are the same TurboVLA, from the same start. The only difference is how fast it decides.",
        "If we let it decide fast, it picks up the bowl and puts it on the plate. But when it decides as slowly as it really does on the Pi, the arm barely moves at first, the bowl slides away, and it never grabs it.",
        "So it's not that the model can't do it. It fails because it's too slow.",
    ]),
    ("3. Our approach: a policy built for the Pi", "35 s", [
        "So we went after three problems, one by one.",
        "First, big models don't fit on the Pi, so we designed a small model that's split across the Pi's NPU and CPU.",
        "Second, when decisions are slow, the robot's acting on a scene it saw a while ago, so it grabs where the object used to be. So we made our model decide within one control step, fast enough that the object has barely moved.",
        "Third, small models lose skill easily. So we have the big model, π0.5, label the states our student actually ends up in, and that keeps its skill.",
        "Let's go through them one by one.",
    ]),
    ("4. Model architecture", "40 s", [
        "Our model has three parts.",
        "The vision encoder is a 9.5M CNN, distilled from CLIP. A spatial softmax picks out keypoints, like the gripper, the bowl and the plate. In int8 on the NPU, it takes 10 ms.",
        "The language encoder is CLIP's text encoder. It only runs once per task, so it doesn't cost anything per step.",
        "And then there's a 12M flow-matching head on the CPU. Its output looks just like π0.5's, so we can distill from π0.5 directly.",
        "It outputs 8 actions at a time, and each action is 7 numbers: how much to move, how much to rotate, and the gripper.",
    ]),
    ("5. Optimization and implementation", "30 s", [
        "Here's where the time actually goes.",
        "At the bottom, our model takes 47 ms per plan, and while the arm's running 8 actions, the next plan's being computed in the background. So the arm never stops.",
        "TurboVLA's different. It thinks for 1.2 seconds with the arm stopped, and only then does it move.",
        "At the top, we zoom into our 47 ms: about 10 ms for the vision encoder on the NPU, and about 30 ms for the head on the CPU. So it fits inside the 50 ms control step.",
    ]),
    ("6. Training: keep the skill", "40 s", [
        "Small models lose skill easily, so each part learns by copying a big model.",
        "The vision encoder learns to give the same feature map as CLIP, and the head learns to give the same actions as π0.5.",
        "The key is which states it learns on. If you only use demonstrations, it only ever sees the good path, so once it drifts off, it's somewhere it's never been.",
        "So we use DAgger. The student drives by itself, mistakes and all, π0.5 labels every state it ends up in, and we retrain on those labels.",
        "On the Pi, with a moving target, this beat demonstrations-only on every suite. And it's cheap: about half an hour on one RTX 3090.",
    ]),
    ("7. Experiment setting", "30 s", [
        "We ran our experiments on LIBERO-PRO. We only use two of its changes, new object looks and reworded instructions, and on top of that, we make the object slide at 10 cm per second.",
        "We left out swapped positions because even π0.5 does badly there, and new tasks because every policy is close to zero.",
        "Our baselines are the small VLAs that can actually run on a Pi: TurboVLA and SmolVLA.",
        "First, we measure how long each policy takes to decide on the Pi. Then we plug that delay into simulation on an RTX 3090 and test there.",
    ]),
    ("8. Results", "35 s", [
        "Here are the results. Our policy's the smallest, but it succeeds the most. It's ahead of TurboVLA, and way ahead of SmolVLA.",
        "Looking at each suite, we win on Spatial and Object, and on the long tasks, LIBERO-10, we're a bit behind TurboVLA.",
        "We also ran the Goal suite, and we came out on top there too.",
        "And when we ran the same episodes on the real Pi, we clearly beat TurboVLA.",
    ]),
    ("9. Ablation: training and speed both help", "35 s", [
        "So, did we win just because we're faster? To check, we slowed our policy down on purpose, to TurboVLA's 1.2 seconds.",
        "Even at the same 1.2 seconds, we're ahead by 9.4 points. That's from the training.",
        "And running at our own speed, 50 ms, gives us another 3.6 points. That's from the speed.",
        "So both matter: the way we train, and the fast model.",
    ]),
    ("10. Demo", "25 s", [
        "Let's watch a video. The task is to put the bowl next to the plate onto the plate, and the bowls keep sliding.",
        "On the left, our policy gets to the bowl in 2 seconds and puts it on the plate at 4.5 seconds.",
        "On the right, TurboVLA barely moves for the first 3 seconds, the bowl slides away, it shows up late, and it never grabs it.",
    ]),
    ("11. Conclusion", "20 s", [
        "So, to wrap up. Big VLAs are too slow on a Raspberry Pi, so when the object moves, they miss it.",
        "We built a small policy for the Pi's NPU and CPU that decides in under 50 ms,",
        "and with distillation and on-policy training, it keeps the big model's skill.",
        "So with the Pi's real delays, it beats bigger VLAs, and both the training and the speed help.",
    ]),
    ("12. Thank you", "5 s", [
        "Thanks for listening! We're happy to take any questions.",
    ]),
]

doc = Document()
st = doc.styles['Normal']
st.font.name = 'Calibri'; st.font.size = Pt(12)
doc.add_heading('Talk script (slides 1–12, about 6 minutes)', level=0)
doc.add_paragraph('A Real-Time Robot Policy on a Raspberry Pi · Team 6')
for title, dur, lines in SLIDES:
    h = doc.add_heading(title, level=1)
    r = h.add_run(f'   ({dur})'); r.font.size = Pt(11); r.font.color.rgb = RGBColor(0x7F, 0x7F, 0x7F)
    for ln in lines:
        doc.add_paragraph(ln).paragraph_format.space_after = Pt(4)
doc.save('script_en.docx')
print('ok')
