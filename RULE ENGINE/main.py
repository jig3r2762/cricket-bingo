import csv
from BACKEND.Game.achievement_loader import load_player_achievements
from BACKEND.Game.player_normalizer import normalize_player


def load_players():
    achievements = load_player_achievements("GameData/player_achievements_1.csv")
    players = []

    with open("GameData/players_master.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            player = normalize_player(row)

            pid = str(row.get("player_id")).strip()
            ach = achievements.get(pid, {})

            # Store raw achievements (optional)
            player["achievements"] = ach

            # -------------------------------
            # Initialize derived fields
            # -------------------------------
            player["ipl_teams"] = []  # IMPORTANT
            player["Played IPL"] = False
            player["Played ODI"] = False
            player["Played Test"] = False
            player["Played T20I"] = False

            player["WC Wickets"] = 0
            player["World Cup Century"] = 0

            # -------------------------------
            # Process achievements
            # -------------------------------
            for k, v in ach.items():
                key = k.strip().upper()

                if key == "IPL_TEAM" and v:
                    team = v.strip().upper()
                    if team not in player["ipl_teams"]:
                        player["ipl_teams"].append(team)

                elif key == "IPL_PLAYER":
                    player["Played IPL"] = bool(int(v))

                elif key == "ODI_PLAYER":
                    player["Played ODI"] = bool(int(v))

                elif key == "TEST_PLAYER":
                    player["Played Test"] = bool(int(v))

                elif key == "T20I_PLAYER":
                    player["Played T20I"] = bool(int(v))

                elif key == "WC_WICKETS":
                    player["WC Wickets"] = int(v)

                elif key == "WC_CENTURY":
                    player["World Cup Century"] = int(v)

            # Optional country normalization
            country = row.get("COUNTRY")
            if country:
                player["Country"] = country.strip()

            players.append(player)

    return players
