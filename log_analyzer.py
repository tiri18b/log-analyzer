from pathlib import Path
from collections import Counter

LOG_FILE = Path("sample.log")

def analyze_log(path: Path) -> None:
    if not path.exists():
        print(f"File not found: {path}")
        return

    counters = Counter()
    with path.open("r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            upper = line.upper()
            if "ERROR" in upper:
                counters["ERROR"] += 1
            if "WARNING" in upper:
                counters["WARNING"] += 1
            if "FAILED" in upper:
                counters["FAILED"] += 1
            if "SUCCESS" in upper:
                counters["SUCCESS"] += 1

    print("Log Summary")
    print("-----------")
    for key, value in counters.items():
        print(f"{key}: {value}")

if __name__ == "__main__":
    analyze_log(LOG_FILE)
