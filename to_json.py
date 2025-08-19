import os
import re
import csv
import json

def split_by_period(text: str):
    parts = [p.strip() for p in re.split(r'\.\s*', text.strip())]
    return [p for p in parts if p]

result = {}
with open("./data/test.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        fname = os.path.basename(row["input_img_path"])
        result[fname] = split_by_period(row["caption"])

with open("./resource/caption_val.json", "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=4)

print("json 파일 생성 완료")
