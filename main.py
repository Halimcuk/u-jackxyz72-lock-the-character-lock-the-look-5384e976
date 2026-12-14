#!/usr/bin/env python3
"""Write the locked-character AI video formula (996 chars) to entry.txt."""

import os

FORMULA = """MIRA LOCK: 9yo, round face, amber eyes, cheek mole, teal bob #0E7C86, hoodie #E9B44C, sneakers #FF6B57, head:body 1:4.
1 SHEET: front/side/back, 6 expr, mouths A/E/I/O/U/MBP, hands, swatches. LoRA/adapter 25 imgs, trigger mira9, w.75; else ref-image .85.
2 TEMPLATE: [mira9+anchors verbatim]+[action]+[camera 35mm eye-level push-in]+[lighting]+[flat2D ink cel-shade]; NEG: extra fingers, hair/eye/outfit change, text, morph.
3 CONTINUITY: seed 424242/scene (+1/shot); wardrobe/props fixed (red satchel, brass key); locked background; last frame=next first; 6f dissolve at cuts.
4 SOUND: 1 voice profile (girl 190Hz, 150wpm, -14LUFS); dialogue .35s/word, .4s pauses, lip-sync visemes; ambience -28dB, music -22dB duck -6dB under speech, SFX on action frame.
5 FINISH: 1024x576 denoise .35; fix flicker/drift/fingers; interpolate 12>24fps; upscale 2x 1920x1080; H.264 CRF18, AAC 48kHz.
6 FIX: drift>ref .9, less motion; outfit swap>anchors first; lips off>re-time visemes; flicker>temporal denoise."""


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(FORMULA)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
