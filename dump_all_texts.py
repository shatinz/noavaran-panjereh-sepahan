import json

with open(r"C:\Users\PC\Downloads\rea_143_out\packaging\timeline.json", "r", encoding="utf-8") as f:
    d = json.load(f)

texts = d.get("text", [])
print(f"Total text items: {len(texts)}")

# Group by time ranges and print unique text strings and positions
unique_texts = {}
for item in texts:
    txt = item.get("text", "").strip()
    t0 = item.get("t0", 0)
    t1 = item.get("t1", 0)
    bbox = item.get("bbox", [])
    if txt not in unique_texts:
        unique_texts[txt] = []
    unique_texts[txt].append((t0, t1, bbox))

with open("all_unique_texts.txt", "w", encoding="utf-8") as f:
    for txt, occurrences in sorted(unique_texts.items(), key=lambda kv: kv[1][0][0]):
        f.write(f"Text: '{txt}' ({len(occurrences)} times)\n")
        for t0, t1, bbox in occurrences[:3]:  # print first 3
            f.write(f"  t={t0:.1f}s..{t1:.1f}s, bbox={bbox}\n")
        if len(occurrences) > 3:
            f.write(f"  ... and {len(occurrences)-3} more\n")

print("Saved all_unique_texts.txt")
