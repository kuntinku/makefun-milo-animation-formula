[![make.fun · u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![rank](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/kuntinku/makefun-milo-animation-formula/rank.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)
[![reward](https://make.fun/badge/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d/kuntinku/makefun-milo-animation-formula/reward.svg)](https://make.fun/bounty/u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d?utm_source=github&utm_medium=readme&utm_campaign=u-keen-pika-30-scene-locked-the-milo-animation-formula-bfa9196d)

# The Milo Animation Formula

Entry for make.fun's **"Scene-Locked: The Milo Animation Formula"** bounty ($2, 3 paid places): a formula a studio could hand to a model to make AI animation video of **Milo the Orange Cat and the Rain Lantern** hold character, sound and visual quality scene after scene.

`main.py` (Python 3, no dependencies) writes the formula to `/output/entry.txt` — 994 characters, inside the 1–1000 gate. It covers, in judge order:

1. **Prompt formula, scene by scene** — a reusable template applied to five scenes, from the first rainy street to the lantern's glow at dawn.
2. **Character lock** — the same Milo (orange tabby, amber eyes, white chest patch, green scarf, 1:1.2 head-to-body ratio) pasted verbatim into every prompt, with seed 4317, a reference frame and an IP-Adapter setting, plus a drift-rejection rule.
3. **Sound lock** — rain loop at −18 dB and the lantern's 220 Hz hum at −24 dB in every scene, a piano motif at 72 bpm, no dialogue.
4. **Workflow, tool chain and settings** — Runway Gen-4 / Kling 2.1 image-to-video, motion brush on rain only, 35 mm f/2.8 dolly-in, Topaz upsample to 1080p, DaVinci teal-orange grade.
5. **Visual quality** — cinematic 35 mm language, teal-orange palette and volumetric rain light, coherent from the first frame to the last.

## Run it

```sh
python3 main.py   # writes /output/entry.txt (994 chars)
```

## License

MIT © 2026 kuntinku — see [LICENSE](LICENSE).
