import json
from pathlib import Path

INPUT_FILE = Path("instagram_reels.json")
OUTPUT_FILE = Path("instagram_reels_fixed.json")


def main():
    # Read the file
    with open(INPUT_FILE, "r", encoding="utf-8") as f:
        data = json.load(f)

    # Rewrite as properly formatted JSON
    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(
            data,
            f,
            indent=2,
            ensure_ascii=False
        )

    print(f"Valid JSON!")
    print(f"Items: {len(data)}")
    print(f"Saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()