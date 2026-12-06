import json

with open(r"C:\Users\PC\Downloads\rea_143_out\breakdown.json", "r", encoding="utf-8") as f:
    data = json.load(f)

pkg = data.get("packaging", {})
cues = pkg.get("text_cues", [])
ocr = pkg.get("ocr", [])

with open("text_details.txt", "w", encoding="utf-8") as out:
    out.write(f"text_cues count: {len(cues)}, ocr count: {len(ocr)}\n\n")
    out.write("=== TEXT CUES ===\n")
    for i, c in enumerate(cues):
        out.write(f"#{i:03d} t={c.get('t0', 0):.2f}..{c.get('t1', 0):.2f} text='{c.get('text', '')}' bbox={c.get('bbox')} kind={c.get('kind')}\n")
