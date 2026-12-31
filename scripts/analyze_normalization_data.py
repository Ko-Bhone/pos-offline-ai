import json
import re
from collections import Counter
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = (ROOT_DIR / "tests/fixtures/text_normalization/cases.json")

def analyze_dataset():
     with DATA_PATH.open(encoding="utf-8") as file:
         dataset = json.load(file)

     categories = Counter()
     myanmar_digits = 0
     compact_units = 0

     for record in dataset:
         text = record["input"]

         categories[record["category"]] += 1

         if re.search(r"[၀-၉]", text):
             myanmar_digits += 1

         if re.search(r"[0-9၀-၉](?:kg|ml|mg|g|l)\b", text, re.IGNORECASE):
             compact_units += 1

     print("==Dataset Analysis===")
     print(f"Total records: {len(dataset)}")
     print(f"Myanmar digit records: {myanmar_digits}")
     print(f"Compact units records: {compact_units}")
     print("\nCategories:")

     for category, count in categories.items():
         print(f"{category}: {count}")

if __name__ == "__main__":
    analyze_dataset()
