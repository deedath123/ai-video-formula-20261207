#!/usr/bin/env python3
"""Best AI Video Formula for Animation -- Lock Character, Sound & Quality.

Writes the formula text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output).
Stdlib only. Deterministic: identical bytes on every run.
"""

import os
from pathlib import Path

ENTRY = """FORMULA: Milo the Orange Cat and the Rain Lantern.
1) CHARACTER SHEET (paste verbatim always): "Milo, small orange tabby cat, big green eyes, blue knitted scarf, glowing paper lantern." Seed 4177 + ref milo.png every prompt; never reword it.
2) PROMPT TEMPLATE: "[Pixar 3D, 9:16, 24fps, warm light] [CHARACTER SHEET] [ACTION], [SETTING], [CAMERA], seed 4177, ref milo.png".
3) TOOL CHAIN: Runway Gen-4 (seed lock) -> ElevenLabs "Milo-warm" -> Suno piano 72bpm -> CapCut stitch/grade.
4) SETTINGS: 1080x1920, 24fps, motion 3/10, 5s/scene, one style.
5) SOUND LOCK: rain -18dB; piano -24dB; Milo meows only; SFX duck -6dB under meows.
6) SCENES: S1 Milo walks alone in rain, lantern unlit, soft meow. S2 lantern lights gold, rain turns sparkles, piano swells. S3 Milo shares light with friends under one umbrella, all smile.
7) HANDOFF: end each scene on the next scene's first frame; re-check seed/ref/sheet before each render; reject frames where eyes, scarf or lantern change."""

EXPECTED_CHARS = None  # filled in by the verification step, not enforced here


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
