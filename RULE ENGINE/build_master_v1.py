import csv
import glob
import os

INPUT_DIR = "newdata"
OUTPUT_FILE = "GameData/players_master_v1.csv"

EXPECTED_COLUMNS = [
    "player_id",
    "name",
    "country",
    "batting_hand",
    "bowling_type",
    "role",
    "is_active",
]

MASTER_ROWS = []
GLOBAL_ID = 1


def normalize(value):
    if value is None:
        return ""
    return str(value).strip().upper()


for filepath in glob.glob(os.path.join(INPUT_DIR, "*.csv")):
    with open(filepath, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            # Validate columns
            missing = [c for c in EXPECTED_COLUMNS if c not in row]
            if missing:
                raise Exception(f"{filepath} missing columns: {missing}")

            player = {
                "player_id": GLOBAL_ID,
                "name": row["name"].strip(),
                "country": normalize(row["country"]),
                "batting_hand": normalize(row["batting_hand"]),
                "bowling_type": normalize(row["bowling_type"]),
                "role": normalize(row["role"]),
                "is_active": int(row["is_active"]),
            }

            MASTER_ROWS.append(player)
            GLOBAL_ID += 1


# Write master file
os.makedirs("GameData", exist_ok=True)

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "player_id",
            "name",
            "country",
            "batting_hand",
            "bowling_type",
            "role",
            "is_active",
        ],
    )
    writer.writeheader()
    writer.writerows(MASTER_ROWS)

print("✅ players_master_v1.csv created")
print("Total players:", len(MASTER_ROWS))
