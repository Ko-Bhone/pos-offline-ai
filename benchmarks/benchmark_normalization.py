import json
from pathlib import Path
from time import perf_counter

from pos_ai.features.text_normalization import normalize_text

ROOT_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = ROOT_DIR / "tests/fixtures/text_normalization/cases.json"


def benchmark():
    with DATA_PATH.open(encoding="utf-8") as file:
        cases = json.load(file)

    products = [case["input"] for case in cases]
    products = (products * 10000)[:10000]

    start = perf_counter()
    result = [normalize_text(product) for product in products]
    elapsed = perf_counter() - start

    print(f"Total products: {len(products)}")
    print(f"Processing time: {elapsed:.6f} seconds")
    print(f"Products/seconds: {len(result) / elapsed:.2f}")
    print(f"Average latency: {elapsed / len(result) * 1000:.4f} ms")


if __name__ == "__main__":
    benchmark()
