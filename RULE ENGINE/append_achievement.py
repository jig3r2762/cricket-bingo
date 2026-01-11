import csv
import os
import re

# ======================================================
# CONFIG (CHANGE ONLY THESE TWO FOR EACH DATASET)
# ======================================================

ACHIEVEMENT_NAME = "WC_T20_CENTURY"
SOURCE_FILE = "Worldcup t20/worldcup_t20_century_players.csv"

OUTPUT_FILE = "player_achievements.csv"
MASTER_FILE = "players_master.csv"

# ======================================================
# NORMALIZATION + MATCHING HELPERS
# ======================================================

def normalize_name(name: str) -> str:
    if not name:
        return ""
    name = name.lower()
    name = name.replace(".", "")
    name = name.replace(",", "")
    name = name.replace("*", "")
    name = re.sub(r"\s+", " ", name)
    return name.strip()


def split_name_parts(name):
    parts = name.split()
    if len(parts) == 1:
        return "", parts[0]
    return " ".join(parts[:-1]), parts[-1]


def get_initials(name):
    parts = name.split()
    initials = [p[0] for p in parts[:-1] if p]
    surname = parts[-1]
    return " ".join(initials), surname


def names_match(a, b):
    """
    Match player names using multiple strategies
    """
    a = normalize_name(a)
    b = normalize_name(b)

    if not a or not b:
        return False

    # 1️⃣ exact match
    if a == b:
        return True

    # 2️⃣ initials + surname
    a_init, a_surname = get_initials(a)
    b_init, b_surname = get_initials(b)

    if a_surname == b_surname and a_init == b_init:
        return True

    # 3️⃣ surname only fallback
    if a_surname == b_surname:
        return True

    return False


# ======================================================
# LOAD MASTER PLAYERS
# ======================================================

player_lookup = {}   # normalized_name -> player_id

with open(MASTER_FILE, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        player_lookup[row["normalized_name"]] = row["player_id"]

print(f"Loaded {len(player_lookup)} players from master")


# ======================================================
# LOAD EXISTING ACHIEVEMENTS (AVOID DUPLICATES)
# ======================================================

existing_rows = set()
existing_data = []

if os.path.exists(OUTPUT_FILE):
    with open(OUTPUT_FILE, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            key = (row["player_id"], row["achievement"], row["value"])
            existing_rows.add(key)
            existing_data.append(row)

print(f"Existing achievements: {len(existing_rows)}")


# ======================================================
# READ SOURCE FILE & MATCH
# ======================================================

new_rows = []
unmatched = []

with open(SOURCE_FILE, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)

    for row in reader:
        raw_name = row.get("player_name", "").strip()

        if not raw_name:
            continue

        matched_player_id = None

        for norm_name, pid in player_lookup.items():
            if names_match(raw_name, norm_name):
                matched_player_id = pid
                break

        if not matched_player_id:
            unmatched.append(raw_name)
            continue

        # value priority: count → runs → wickets → default 1
        value = (
            row.get("count")
            or row.get("runs")
            or row.get("wickets")
            or "1"
        )

        key = (matched_player_id, ACHIEVEMENT_NAME, value)

        if key in existing_rows:
            continue

        new_rows.append({
            "player_id": matched_player_id,
            "achievement": ACHIEVEMENT_NAME,
            "value": value,
            "source": SOURCE_FILE
        })


# ======================================================
# WRITE OUTPUT (APPEND SAFE)
# ======================================================

write_header = not os.path.exists(OUTPUT_FILE)

with open(OUTPUT_FILE, "a", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(
        f,
        fieldnames=["player_id", "achievement", "value", "source"]
    )

    if write_header:
        writer.writeheader()

    for row in new_rows:
        writer.writerow(row)


# ======================================================
# REPORT
# ======================================================

print("======================================")
print(f"✅ Added {len(new_rows)} new achievement rows")
print(f"⚠️ Unmatched names: {len(unmatched)}")

if unmatched:
    print("Sample unmatched:")
    for name in unmatched[:10]:
        print(" -", name)

print("======================================")
