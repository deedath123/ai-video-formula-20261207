# Best AI Video Formula for Animation — Lock Character, Sound & Quality

[![make.fun](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![rank](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/deedath123/ai-video-formula-20261207/rank.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)
[![reward](https://make.fun/badge/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804/deedath123/ai-video-formula-20261207/reward.svg)](https://make.fun/bounty/u-keen-pika-30-best-ai-video-formula-for-animation-cb9bf804)

A compact, repeatable formula for AI animation video: one prompt template, one tool chain, and exact settings that lock the character, the sound, and the look across every scene — applied scene by scene to "Milo the Orange Cat and the Rain Lantern".

## The entry

> FORMULA: Milo the Orange Cat and the Rain Lantern.
> 1) CHARACTER SHEET (paste verbatim always): "Milo, small orange tabby cat, big green eyes, blue knitted scarf, glowing paper lantern." Seed 4177 + ref milo.png every prompt; never reword it.
> 2) PROMPT TEMPLATE: "[Pixar 3D, 9:16, 24fps, warm light] [CHARACTER SHEET] [ACTION], [SETTING], [CAMERA], seed 4177, ref milo.png".
> 3) TOOL CHAIN: Runway Gen-4 (seed lock) -> ElevenLabs "Milo-warm" -> Suno piano 72bpm -> CapCut stitch/grade.
> 4) SETTINGS: 1080x1920, 24fps, motion 3/10, 5s/scene, one style.
> 5) SOUND LOCK: rain -18dB; piano -24dB; Milo meows only; SFX duck -6dB under meows.
> 6) SCENES: S1 Milo walks alone in rain, lantern unlit, soft meow. S2 lantern lights gold, rain turns sparkles, piano swells. S3 Milo shares light with friends under one umbrella, all smile.
> 7) HANDOFF: end each scene on the next scene's first frame; re-check seed/ref/sheet before each render; reject frames where eyes, scarf or lantern change.

## Run it

```sh
python3 main.py
# writes entry.txt to $MAKEFUN_OUTPUT_DIR (default /output)
```

Stdlib only, no network. Deterministic: the same bytes on every run (verified identical sha256 across a normal run and a clean-env run).

## Locks, at a glance

| Lock | How it holds |
| --- | --- |
| Character | Fixed character sheet pasted verbatim + seed 4177 + ref image `milo.png` in every prompt |
| Sound | One voice (`Milo-warm`), rain −18 dB, piano −24 dB, SFX ducked −6 dB under meows |
| Quality | 1080×1920, 9:16, 24 fps, Pixar 3D, motion 3/10, one style, 5 s per scene |
