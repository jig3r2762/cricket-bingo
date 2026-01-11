import csv
from collections import defaultdict


def load_player_achievements(path):
    achievements = defaultdict(dict)

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            pid = str(row["player_id"]).strip()

            key = row["achievement"]
            value = row.get("value")

            # convert numeric if possible
            try:
                value = int(value)
            except (ValueError, TypeError):
                pass

            # Handle IPL_TEAM specially - can have multiple values
            if key == "IPL_TEAM":
                if key not in achievements[pid]:
                    achievements[pid][key] = []
                if value and value not in achievements[pid][key]:
                    achievements[pid][key].append(value)
            else:
                achievements[pid][key] = value

    return achievements
