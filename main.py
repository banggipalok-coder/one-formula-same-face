#!/usr/bin/env python3
import os, re, sys
from pathlib import Path

ENTRY = """ONE FORMULA, SAME FACE: MIRA SOLEN, 5 SLOTS, 5 PALETTE HEXES, 3 SCENES, 10 CHECKS
Mira Solen, age band 28-32 years, 1 identity reused in 100% of outputs.
FACE LOCK F1-F6 (paste verbatim, 0 edits): oval 1.35:1 height:width.
F1 thirds: hairline-brow 32%, brow-nose 34%, nose-chin 34% of face height.
F2 eyes: almond, gap 1.0 eye-width, iris #3B2A20, upper lid line 2px.
F3 nose/lips: nose width 0.9 eye-widths; lips #A85B4A, lower:upper 1.4:1.
F4 hair: #1A1A1E bob, ends 0-5mm above chin, left parting 70:30, no fringe.
F5 mark: mole #2A1A12, 3mm dia, 8mm below left eye, 4mm left of nose-wing line.
F6 skin/brows: base #C68863, 0 freckles, straight brows, arch rise 2mm max.
STYLE LOCK S1-S4: flat gouache, 3px #1A1A1E ink, paper grain 15%, matte.
S-palette 5 hexes only: #C68863 #1A1A1E #E8DCC8 #B5442C #2E5A4C; 0 new hues.
S-exclude 6: pores, 3D gloss, gradient >2 steps, watermark, text, 6th finger.
LIGHT LOCK L1-L3: key 45deg upper-left, 3200K, key:fill 3:1, rim 0%.
L2 shadow: #4A3528 at 40%, edge blur 12px, shadow falls lower-right 45deg.
L3 catchlight: 1 dot/iris at 10 o'clock, 2px #FFFFFF; 0 second catchlights.
RENDER R1: seed 78448631, steps 32, CFG 7.0, DPM++ 2M Karras, denoise 0.55.
R2 frame: 832x1040 (4:5), face height 35-45%, eyes on upper-third line 33%.
TEMPLATE T (fill 5 slots, keep F+S+L byte-identical):
"Mira Solen, F1-F6 face lock, S1-S4 gouache lock, L1-L3 45deg 3200K lock, {scene}, {action}, wearing {wardrobe}, holding {prop}, mood {mood}, seed 78448631, 832x1040"
Slots 5: {scene}=place+clock time, {action}=1 verb phrase, {wardrobe}=1 outfit+hex, {prop}=1 object, {mood}=1 word.
NEGATIVE N (paste always): "different woman, age shift >2y, mole moved, right parting, blue light, photoreal, 3D, extra fingers" (8 bans).
SCENE 1/3: Mira Solen, F1-F6+S1-S4+L1-L3 verbatim, Lisbon tram 08:00, gripping brass rail, wearing deep-green coat #2E5A4C, holding paper map, mood alert, seed 78448631.
SCENE 2/3: Mira Solen, F1-F6+S1-S4+L1-L3 verbatim, Kyoto market 17:30, selecting persimmons, wearing rust wrap #B5442C, holding woven basket, mood calm, seed 78448631.
SCENE 3/3: Mira Solen, F1-F6+S1-S4+L1-L3 verbatim, Reykjavik harbour 21:00, coiling rope, wearing cream parka #E8DCC8, holding lantern, mood tired, seed 78448631.
QC CHECKLIST 10 (10/10 pass or reject; fix = change 1 slot, never F/S/L):
Q1 mole: left side, drift <=2mm at 832px width; fail->raise CFG +0.5.
Q2 eyes: gap 0.9-1.1 widths, iris delta-E <6 vs #3B2A20; fail->re-seed +1.
Q3 thirds: each third 30-36%; fail->add "oval 1.35:1" weight 1.2x.
Q4 hair: left 70:30 parting, ends 0-5mm above chin; fail->ban "fringe".
Q5 palette: 5 swatches delta-E <=8 vs S-hexes; fail->drop offending hue.
Q6 light dir: brightest cheek upper-left, shadow lower-right 45deg +/-10deg.
Q7 temp: highlight 3000-3400K, blue channel <=110% of red on skin.
Q8 catchlight: 10 o'clock +/-1h, 1/iris; fail->ban "window reflection".
Q9 line: ink 2-4px, skin gradient <=2 steps; fail->steps 32->36.
Q10 frame/hands: face 35-45% height, 5 fingers/hand, eyes at 33% +/-3%.
Reuse Mira Solen in 30s: copy T+N, fill 5 slots, generate 4, keep first 10/10 QC pass.
"""

def outdir():
    e = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if e: return Path(e)
    if len(sys.argv) > 1: return Path(sys.argv[1])
    p = Path("/output")
    if p.is_dir(): return p
    return (Path.cwd() / "output").resolve()

def validate(t):
    errs = []
    if len(t) > 4000: errs.append("length")
    try: t.encode("ascii")
    except Exception: errs.append("ascii")
    for k in ["Mira Solen","FACE LOCK","STYLE LOCK","LIGHT LOCK","QC CHECKLIST","78448631","45deg","3200K","F1","F6","L3","NEGATIVE"]:
        if k not in t: errs.append(k)
    slots = sorted(set(re.findall(r"\{[a-z]+\}", t)))
    if slots != ["{action}","{mood}","{prop}","{scene}","{wardrobe}"]: errs.append(f"slots={slots}")
    scenes = [l for l in t.splitlines() if l.startswith("SCENE ")]
    if len(scenes) != 3: errs.append("scenes")
    for s in scenes:
        if "Mira Solen" not in s or "F1-F6+S1-S4+L1-L3 verbatim" not in s or "78448631" not in s:
            errs.append("scene-lock")
    pal_line = next((l for l in t.splitlines() if l.startswith("S-palette")), "")
    pal = re.findall(r"#[0-9A-F]{6}", pal_line)
    if len(pal) != 5: errs.append(f"palette={pal}")
    for s in scenes:
        wh = re.findall(r"#[0-9A-F]{6}", s)
        if not wh or any(h not in pal for h in wh): errs.append(f"wardrobe-hex={wh}")
    for i in range(1, 11):
        if f"Q{i} " not in t and f"Q{i}:" not in t: errs.append(f"Q{i}")
    lines = [l for l in t.splitlines() if l.strip()]
    vague = [l for l in lines if not re.search(r"[0-9#]", l)]
    if vague: errs.append(f"no-number-lines={vague}")
    for w in ["high quality","keep consistent","beautiful","stunning","masterpiece"]:
        if w in t.lower(): errs.append(f"vague:{w}")
    if t.count("Mira Solen") < 6: errs.append("name-count")
    return errs

def density(t):
    lines = [l for l in t.splitlines() if l.strip()]
    dense = sum(1 for l in lines if re.search(r"[0-9#]", l))
    return dense, len(lines)

def main():
    errs = validate(ENTRY)
    d = outdir(); d.mkdir(parents=True, exist_ok=True)
    f = d / "entry.txt"
    f.write_text(ENTRY, encoding="ascii")
    os.chmod(f, 0o644)
    back = f.read_text(encoding="ascii")
    committed = Path(__file__).resolve().parent / "entry.txt"
    match = committed.is_file() and committed.read_text(encoding="ascii") == ENTRY
    ok = not errs and back == ENTRY and match
    dn, dl = density(ENTRY)
    print(f"chars={len(ENTRY)} lines={ENTRY.count(chr(10))} scenes={ENTRY.count('SCENE ')} dense_lines={dn}/{dl} slots=5 palette_hexes=5 qc=10")
    print("RESULT PASS" if ok else f"RESULT FAIL errs={errs} match={match}")
    return 0 if ok else 1

if __name__ == "__main__":
    raise SystemExit(main())
