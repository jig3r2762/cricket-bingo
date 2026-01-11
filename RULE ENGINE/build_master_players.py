import csv
import glob
import os
import re

INPUT_DIR = "Data/newdata"
OUTPUT_FILE = "players_master_v1.csv"


def normalize_name(name):
    if not name:
        return ""
    name = name.lower()
    name = name.replace(".", "").replace(",", "").replace("*", "")
    name = re.sub(r"\s+", " ", name)
    return name.strip()


players = []
seen = set()
player_id = 1

csv_files = glob.glob(os.path.join(INPUT_DIR, "*.csv"))

for file in csv_files:
    with open(file, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            name = row.get("name", "").strip()
            if not name:
                continue

            normalized = normalize_name(name)
            if normalized in seen:
                continue

            seen.add(normalized)

            players.append({
                "player_id": player_id,
                "name": name,
                "normalized_name": normalized,
                "country": row.get("country", "").upper(),
                "batting_hand": row.get("batting_hand", ""),
                "bowling_type": row.get("bowling_type", ""),
                "role": row.get("role", ""),
                "is_active": row.get("is_active", "0")
            })

            player_id += 1


# Write output
with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=[
            "player_id",
            "name",
            "normalized_name",
            "country",
            "batting_hand",
            "bowling_type",
            "role",
            "is_active"
        ]
    )
    writer.writeheader()
    writer.writerows(players)

print("✅ players_master_v1.csv created")
print("Total players:", len(players))
