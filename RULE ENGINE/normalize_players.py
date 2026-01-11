import csv
import glob
import re
from collections import defaultdict

# ----------------------------
# Helpers
# ----------------------------
def normalize_name(name: str):
    if not name:
        return ""

    name = name.lower()
    name = name.replace(".", "")
    name = name.replace("*", "")
    name = name.replace(",", "")
    name = re.sub(r"\s+", " ", name)
    name = name.strip()
    return name


# ----------------------------
# Collect all names
# ----------------------------
all_names = []
source_map = defaultdict(set)

csv_files = glob.glob("**/*.csv", recursive=True)

for file in csv_files:
    if "players_master" in file or "unmatched" in file:
        continue

    try:
        with open(file, newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)

            for row in reader:
                for key in row.keys():
                    if "player" in key.lower():
                        raw_name = row[key].strip()
                        if raw_name:
                            norm = normalize_name(raw_name)
                            all_names.append(norm)
                            source_map[norm].add(file)
    except Exception:
        continue


# ----------------------------
# Deduplicate normalized names
# ----------------------------
unique_names = sorted(set(all_names))

# ----------------------------
# Assign player IDs
# ----------------------------
players_master = []
unmatched = []

for idx, name in enumerate(unique_names, start=1):
    if len(name) < 3:
        unmatched.append((name, name, "too_short"))
        continue

    players_master.append([
        idx,
        name.title(),
        name
    ])


# ----------------------------
# Save players_master.csv
# ----------------------------
with open("players_master.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["player_id", "canonical_name", "normalized_name"])
    writer.writerows(players_master)

# ----------------------------
# Save unmatched list
# ----------------------------
with open("unmatched_names.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["raw_name", "normalized_name", "source"])
    for n in unmatched:
        writer.writerow(n)

print("✅ players_master.csv created")
print("✅ unmatched_names.csv created")
print(f"Total unique players: {len(players_master)}")
