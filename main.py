#!/usr/bin/env python3
"""Milo Animation Formula -- make.fun bounty entry.

Writes the animation formula for "Milo the Orange Cat and the Rain
Lantern" to /output/entry.txt. The text is a fixed, self-contained
formula: character lock, scene-by-scene application, sound lock,
workflow/toolchain with settings, and a prompt template -- all inside
the 1-1000 character gate. No network, no input files, deterministic.
"""

import os

ENTRY = """MILO FORMULA — Milo the Orange Cat and the Rain Lantern

CHARACTER LOCK (verbatim in every prompt): "Milo, orange tabby cat, amber eyes, white chest patch, green scarf, 1:1.2 head-to-body ratio." Seed 4317, ref Milo_ref.png, IP-Adapter 0.62; reject frames drifting >5% from ref.

SCENES (5x5s, 24fps, 1280x720): 1 Rainy street — Milo under an awning, lantern unlit. 2 First glow — lantern ignites, warm light on wet cobbles. 3 Chase — Milo follows floating sparks. 4 Storm peak — rain sheets, lantern shields him. 5 Dawn — lantern dims, Milo asleep beside it.

SOUND LOCK: rain loop -18dB every scene; lantern hum 220Hz sine -24dB; piano C-Am-F-G, 72bpm; no dialogue, one soft meow in S3 only.

WORKFLOW: Runway Gen-4/Kling 2.1 image-to-video, motion brush on rain only, slow dolly-in 35mm f/2.8; Topaz upsample 1080p; DaVinci teal-orange grade, grain 12, bloom 0.3.

TEMPLATE: "[CHARACTER LOCK] + [scene action], rainy night street, cinematic, 35mm, teal-orange, volumetric rain — seed 4317."
"""

OUTPUT_PATH = os.environ.get("OUTPUT_PATH", "/output/entry.txt")


def main() -> None:
    try:
        os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
        path = OUTPUT_PATH
    except OSError:
        os.makedirs("output", exist_ok=True)
        path = os.path.join("output", "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
