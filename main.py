#!/usr/bin/env python3
"""Entry for make.fun bounty: Best AI Video Formula for Animation — Lock Character, Sound & Quality"""
import os

TEXT = "AI ANIMATION VIDEO FORMULA — LOCK CHARACTER, SOUND & QUALITY\n\nPROMPT TEMPLATE (use for every scene, only the action line changes):\n\"[CHARACTER SHEET] in [SETTING], [ACTION], [MOOD] lighting, Pixar-style 3D animation, 9:16 vertical, 24fps, soft warm light, gentle motion, no text, no watermark. Seed 4242. Reference image: milo_ref.png.\"\n\nCHARACTER LOCK — Milo the Orange Cat:\n- Character sheet (paste verbatim into every prompt): \"Milo, a small orange tabby cat with big green eyes and a blue knitted scarf.\"\n- Fixed seed 4242 + the same reference image (milo_ref.png) in every scene; never re-describe Milo, only copy the sheet.\n- Style lock: \"Pixar-style 3D\" in every prompt; same scarf colour, same eye colour, same size in every shot.\n\nSOUND LOCK:\n- One voice per character: Milo's warm meow is always the same voice (voice ID milo_warm_01, same pitch and pace).\n- Sound design: soft rain throughout, gentle piano underneath, no other music; rain volume drops 30% when the lantern lights.\n- Music plan: one piano motif, same tempo (72 BPM), reused in all three scenes.\n\nQUALITY LOCK:\n- 9:16 vertical, 24fps, 1080x1920; smooth motion (motion strength 0.35, no fast pans); soft warm lighting; render every scene, pick the best take, never mix styles.\n\nWORKFLOW (repeat per scene):\n1. Write the scene prompt from the template (change only the ACTION line).\n2. Generate 3 takes with seed 4242 + milo_ref.png; keep the take where Milo's scarf and eyes match the sheet.\n3. Add sound: rain bed + piano motif + Milo's voice (milo_warm_01).\n4. Check against the previous scene: same Milo, same light, same rain; fix drift before moving on.\n\nTOOLCHAIN & SETTINGS:\n- Image/video model with seed + reference-image support (e.g. Runway, Kling or Pika); image 1080x1920, video 24fps, 5 seconds per scene; motion strength 0.35; negative prompt: \"text, watermark, extra limbs, changed colours\".\n- Edit in CapCut or DaVinci Resolve; audio in Audacity; export H.264, 1080x1920, 24fps.\n\nAPPLIED TO \"MILO THE ORANGE CAT AND THE RAIN LANTERN\":\n- Scene 1 — Milo walks alone through gentle rain, lantern unlit. ACTION: \"Milo walks slowly through gentle rain down a quiet street, holding an unlit paper lantern.\" Sound: rain + piano, no meow.\n- Scene 2 — The lantern lights up warm gold and rain turns to sparkles. ACTION: \"The paper lantern in Milo's paws lights up warm gold; raindrops around him turn to golden sparkles.\" Sound: rain drops 30%, piano motif rises, Milo's soft happy meow.\n- Scene 3 — Milo shares the light with his friends under one big umbrella. ACTION: \"Milo holds the glowing lantern high under one big umbrella while two kitten friends gather close, smiling.\" Sound: rain + piano + Milo's warm meow, friends' soft purrs.\n\nCONSISTENCY ACROSS SCENES:\n- Same character sheet + seed 4242 + milo_ref.png in every prompt; same piano motif at 72 BPM; same warm-gold lantern light from Scene 2 onward; check each new scene against the previous frame before locking it."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        out_dir = "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(TEXT)
    try:
        os.chmod(path, 0o644)
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
