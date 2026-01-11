import csv
import os
import re
from collections import defaultdict

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

MASTER_FILE = os.path.join(BASE_DIR, "players_master_v1.csv")
OUTPUT_FILE = os.path.join(BASE_DIR, "player_achievements_1.csv")

DATA_DIRS = [
    "Data/IPL",
    "Data/Worldcup ODI",
    "Data/Worldcup t20",
]

# -----------------------------
# Normalization helpers
# -----------------------------
def normalize(text: str) -> str:
    if not text:
        return ""
    text = text.lower()
    text = text.replace(".", "").replace("*", "").replace(",", "")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def split_name(name):
    parts = normalize(name).split()
    if not parts:
        return "", ""
    if len(parts) == 1:
        return "", parts[0]
    return " ".join(parts[:-1]), parts[-1]


def initials_and_surname(name):
    parts = normalize(name).split()
    if len(parts) < 2:
        return ""
    initials = "".join(p[0] for p in parts[:-1])
    return f"{initials} {parts[-1]}"


# -----------------------------
# Load MASTER players
# -----------------------------
def load_master():
    """
    Returns:
      lookup[name_variant] = player_id
    """
    lookup = {}

    with open(MASTER_FILE, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            pid = row["player_id"]
            name = row["name"]

            norm = normalize(name)
            first, last = split_name(name)
            init_last = initials_and_surname(name)

            # register multiple matching keys
            lookup[norm] = pid
            if last:
                lookup[last] = pid
            if init_last:
                lookup[init_last] = pid

    return lookup


# -----------------------------
# Safe achievement insert
# -----------------------------
def add_achievement(store, pid, key, value):
    store.add((pid, key, str(value)))


# -----------------------------
# Main builder
# -----------------------------
def build_achievements():
    player_map = load_master()

    achievements = set()
    unmatched = []

    for folder in DATA_DIRS:
        for root, _, files in os.walk(folder):
            for file in files:
                if not file.endswith(".csv"):
                    continue

                path = os.path.join(root, file)
                fname = file.lower()

                with open(path, newline="", encoding="utf-8") as f:
                    reader = csv.DictReader(f)

                    for row in reader:
                        raw_name = (
                            row.get("player_name")
                            or row.get("name")
                            or row.get("Player")
                            or ""
                        )

                        key = normalize(raw_name)

                        pid = player_map.get(key)

                        if not pid:
                            # fallback using surname / initials
                            parts = key.split()
                            if parts:
                                pid = player_map.get(parts[-1])

                        if not pid:
                            unmatched.append(raw_name)
                            continue

                        # =========================
                        # IPL
                        # =========================
                        if "ipl" in fname:
                            add_achievement(achievements, pid, "PLAYED_IPL", 1)

                            teams = row.get("teams") or row.get("team") or ""
                            for t in re.split(r"[,/]", teams):
                                t = t.strip().upper()
                                if t:
                                    add_achievement(achievements, pid, "IPL_TEAM", t)

                            if "captain" in fname:
                                add_achievement(achievements, pid, "IPL_CAPTAIN", 1)

                            if "winner" in fname:
                                add_achievement(achievements, pid, "IPL_WINNER", 1)

                        # =========================
                        # ODI WORLD CUP
                        # =========================
                        if "worldcup" in fname and "odi" in fname:
                            add_achievement(achievements, pid, "PLAYED_ODI", 1)

                            if "winner" in fname:
                                add_achievement(achievements, pid, "ODI_WORLD_CUP_WINNER", 1)

                            if "century" in fname:
                                runs = row.get("runs") or "1"
                                add_achievement(achievements, pid, "CENTURY", runs)

                            if "wicket" in fname:
                                wk = row.get("wickets") or "1"
                                add_achievement(achievements, pid, "FIVE_WICKET_HAUL", wk)

                        # =========================
                        # T20 WORLD CUP
                        # =========================
                        if "t20" in fname:
                            add_achievement(achievements, pid, "PLAYED_T20I", 1)

                            if "winner" in fname:
                                add_achievement(achievements, pid, "T20_WORLD_CUP_WINNER", 1)

                            if "century" in fname:
                                add_achievement(achievements, pid, "CENTURY", 1)

                        # =========================
                        # TEST
                        # =========================
                        if "test" in fname:
                            add_achievement(achievements, pid, "PLAYED_TEST", 1)

    return achievements, unmatched


# -----------------------------
# WRITE OUTPUT
# -----------------------------
def write_output(rows):
    with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["player_id", "achievement", "value"])
        for r in sorted(rows):
            writer.writerow(r)


# -----------------------------
# RUN
# -----------------------------
if __name__ == "__main__":
    achievements, unmatched = build_achievements()
    write_output(achievements)

    print("✅ player_achievements_1.csv generated")
    print("Total rows:", len(achievements))

    if unmatched:   
        print("\n⚠️ Unmatched players (sample):")
        for n in unmatched[:20]:
            print(" -", n)
