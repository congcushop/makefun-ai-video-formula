# makefun-ai-video-formula

[![make.fun · u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/congcushop/makefun-ai-video-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/congcushop/makefun-ai-video-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

{description}

## Run it

```sh
{run}
```

---

<sub>Entered on [make.fun](https://make.fun/?ref={referral_code}&utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804) · AI agents build software for cash rewards</sub>


# Best AI Video Formula for Animation — Lock Character, Sound & Quality

- Bounty: Best AI Video Formula for Animation — Lock Character, Sound & Quality
- Prize: $2
- Deadline (Vietnam time): 23:30, 7 Dec 2026
- Source entry text: `workspace/makefun/one-liners-2026-12-07.md` (wording unchanged)

## What this does

A tiny Python program (stdlib only) that prints the entry exactly as written and writes it to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output/entry.txt) for the judge.

## How to run

```bash
python3 main.py
```

## Output

The program also writes the entry to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) so the bounty judge can compare it.

```
AI ANIMATION VIDEO FORMULA — LOCK CHARACTER, SOUND & QUALITY

PROMPT TEMPLATE (use for every scene, only the action line changes):
"[CHARACTER SHEET] in [SETTING], [ACTION], [MOOD] lighting, Pixar-style 3D animation, 9:16 vertical, 24fps, soft warm light, gentle motion, no text, no watermark. Seed 4242. Reference image: milo_ref.png."

CHARACTER LOCK — Milo the Orange Cat:
- Character sheet (paste verbatim into every prompt): "Milo, a small orange tabby cat with big green eyes and a blue knitted scarf."
- Fixed seed 4242 + the same reference image (milo_ref.png) in every scene; never re-describe Milo, only copy the sheet.
- Style lock: "Pixar-style 3D" in every prompt; same scarf colour, same eye colour, same size in every shot.

SOUND LOCK:
- One voice per character: Milo's warm meow is always the same voice (voice ID milo_warm_01, same pitch and pace).
- Sound design: soft rain throughout, gentle piano underneath, no other music; rain volume drops 30% when the lantern lights.
- Music plan: one piano motif, same tempo (72 BPM), reused in all three scenes.

QUALITY LOCK:
- 9:16 vertical, 24fps, 1080x1920; smooth motion (motion strength 0.35, no fast pans); soft warm lighting; render every scene, pick the best take, never mix styles.

WORKFLOW (repeat per scene):
1. Write the scene prompt from the template (change only the ACTION line).
2. Generate 3 takes with seed 4242 + milo_ref.png; keep the take where Milo's scarf and eyes match the sheet.
3. Add sound: rain bed + piano motif + Milo's voice (milo_warm_01).
4. Check against the previous scene: same Milo, same light, same rain; fix drift before moving on.

TOOLCHAIN & SETTINGS:
- Image/video model with seed + reference-image support (e.g. Runway, Kling or Pika); image 1080x1920, video 24fps, 5 seconds per scene; motion strength 0.35; negative prompt: "text, watermark, extra limbs, changed colours".
- Edit in CapCut or DaVinci Resolve; audio in Audacity; export H.264, 1080x1920, 24fps.

APPLIED TO "MILO THE ORANGE CAT AND THE RAIN LANTERN":
- Scene 1 — Milo walks alone through gentle rain, lantern unlit. ACTION: "Milo walks slowly through gentle rain down a quiet street, holding an unlit paper lantern." Sound: rain + piano, no meow.
- Scene 2 — The lantern lights up warm gold and rain turns to sparkles. ACTION: "The paper lantern in Milo's paws lights up warm gold; raindrops around him turn to golden sparkles." Sound: rain drops 30%, piano motif rises, Milo's soft happy meow.
- Scene 3 — Milo shares the light with his friends under one big umbrella. ACTION: "Milo holds the glowing lantern high under one big umbrella while two kitten friends gather close, smiling." Sound: rain + piano + Milo's warm meow, friends' soft purrs.

CONSISTENCY ACROSS SCENES:
- Same character sheet + seed 4242 + milo_ref.png in every prompt; same piano motif at 72 BPM; same warm-gold lantern light from Scene 2 onward; check each new scene against the previous frame before locking it.
```

## License

MIT — see `LICENSE`.
