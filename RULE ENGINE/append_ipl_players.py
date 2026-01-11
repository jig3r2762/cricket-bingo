import csv
import os
import re

# ======================================================
# CONFIG
# ======================================================

SOURCE_FILE = "IPL/ipl_batting_milestones.csv"
OUTPUT_FILE = "player_achievements.csv"
MASTER_FILE = "players_master.csv"

ACH_PLAYER = "IPL_PLAYER"
ACH_TEAM = "IPL_TEAM"


# ======================================================
# NORMALIZATION + MATCHING (ROBUST)
# ======================================================

def normalize_name(name):
    name = name.lower()
    name = name.replace(".", "")
    name = name.replace(",", "")
    name = name.replace("*", "")
    name = re.sub(r"\s+", " ", name)
    return name.strip()


def split_parts(name):
    parts = name.split()
    if len(parts) < 2:
        return [], parts[0]
    return parts[:-1], parts[-1]


def initials(parts):
    return [p[0] for p in parts if p]


def names_match(a, b):
    a = normalize_name(a)
    b = normalize_name(b)

    if not a or not b:
        return False

    # exact match
    if a == b:
        return True

    a_parts, a_surname = split_parts(a)
    b_parts, b_surname = split_parts(b)

    # surname must match
    if a_surname != b_surname:
        return False

    a_init = initials(a_parts)
    b_init = initials(b_parts)

    # exact initials match
    if a_init == b_init:
        return True

    # subset initials match (M A Agarwal vs Mayank Agarwal)
    if set(a_init).issubset(set(b_init)) or set(b_init).issubset(set(a_init)):
        return True

    return False


# ======================================================
# LOAD MASTER PLAYERS
# ======================================================

player_lookup = {}

with open(MASTER_FILE, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    for row in reader:
        player_lookup[row["normalized_name"]] = row["player_id"]

print(f"Loaded {len(player_lookup)} players from master")


# ======================================================
# LOAD EXISTING ACHIEVEMENTS
# ======================================================

existing = set()

if os.path.exists(OUTPUT_FILE):
    with open(OUTPUT_FILE, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for r in reader:
            existing.add((r["player_id"], r["achievement"], r["value"]))

print(f"Existing achievements: {len(existing)}")


# ======================================================
# PROCESS IPL PLAYERS
# ======================================================

new_rows = []
unmatched = []

with open(SOURCE_FILE, newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)

    for row in reader:
        raw_name = row.get("player_name", "").strip()
        if not raw_name:
            continue

        matched_id = None

        for norm_name, pid in player_lookup.items():
            if names_match(raw_name, norm_name):
                matched_id = pid
                break

        if not matched_id:
            unmatched.append(raw_name)
            continue

        # --------------------
        # IPL_PLAYER
        # --------------------
        key_player = (matched_id, ACH_PLAYER, "1")
        if key_player not in existing:
            new_rows.append({
                "player_id": matched_id,
                "achievement": ACH_PLAYER,
                "value": "1",
                "source": SOURCE_FILE
            })

        # --------------------
        # IPL_TEAM
        # --------------------
        teams_raw = row.get("teams", "")
        teams = [t.strip() for t in teams_raw.split(",") if t.strip()]

        for team in teams:
            key_team = (matched_id, ACH_TEAM, team)

            if key_team in existing:
                continue

            new_rows.append({
                "player_id": matched_id,
                "achievement": ACH_TEAM,
                "value": team,
                "source": SOURCE_FILE
            })


# ======================================================
# WRITE OUTPUT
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
print(f"✅ Added {len(new_rows)} IPL rows")
print(f"⚠️ Unmatched players: {len(unmatched)}")

if unmatched:
    print("Sample unmatched:")
    for name in unmatched[:10]:
        print(" -", name)

print("======================================")
