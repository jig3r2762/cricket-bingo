import csv

def load_player_index(path):
    index = {}

    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            key = row["normalized_name"].strip().lower()

            index[key] = {
                "player_id": row["player_id"],
                "canonical_name": row["canonical_name"]
            }

    return index
