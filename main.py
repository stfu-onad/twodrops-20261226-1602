import os

# Revised: impeccably polite surface, sting in "technically" and the closing
# admiration of the culprit's generosity. Under the 180-char gate.
LINE = "Great news, team: we're not out of coffee, we have two drops - so technically nobody has to make more. We can all just admire your generosity."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()
