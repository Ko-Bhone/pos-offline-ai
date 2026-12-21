import platform
import sys

def main():
    print("=" * 40)
    print("Offline POS AI Engine")
    print("Version: 0.1.0")
    print("=" * 40)

    print(f"Python: {sys.version.split()[0]}")
    print(f"OS: {platform.system()}")
    print(f"Architecture: {platform.machine()}")
    print(f"Engine Status: Ready")


if __name__ == "__main__":
    main()