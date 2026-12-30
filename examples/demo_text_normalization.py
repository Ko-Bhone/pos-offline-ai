import platform
import sys
from pos_ai.features.text_normalization import normalize_text

def main():
    # print("=" * 40)
    # print("Offline POS AI Engine")
    # print("Version: 0.1.0")
    # print("=" * 40)
    #
    # print(f"Python: {sys.version.split()[0]}")
    # print(f"OS: {platform.system()}")
    # print(f"Architecture: {platform.machine()}")
    # print(f"Engine Status: Ready")
    products = [
        "COCA COLA 500ML",
        "  ကိုကာကိုလာ ၅၀၀ ML",
        "ဆန် ၂၅ KG",
        "MILO    400G",
        "ဆီ  1.5L",
        "7Up",
        "3M"
    ]

    for product in products:
        result = normalize_text(product)
        print(f"Input : {product!r}")
        print(f"Output : {result!r}")
        print("-" * 40)


if __name__ == "__main__":
    main()