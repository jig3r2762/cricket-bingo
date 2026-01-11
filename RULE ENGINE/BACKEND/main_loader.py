import csv
from Game.achievement_loader import load_player_achievements
from Game.player_normalizer import normalize_player


# Normalize IPL team aliases → canonical names used in rules
IPL_TEAM_MAP = {
    "MI": "MI",
    "MIN": "MI",

    "CSK": "CSK",

    "RCB": "RCB",

    "KKR": "KKR",

    "KXI": "PBKS",
    "PBKS": "PBKS",

    "DCH": "SRH",
    "SUN": "SRH",
    "SRH": "SRH",

    "RRO": "RR",
    "RR": "RR",

    "LSG": "LSG",

    "GT": "GT",
    "GUJ": "GT",

    "DC": "DC",
    "DD": "DC",

    "PWI": "PWI",
    "RPS": "RPS",
}


def load_players():
    achievements = load_player_achievements("GameData/player_achievements_complete.csv")
    players = []

    with open("GameData/players_master_v1.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)

        for row in reader:
            player = normalize_player(row)

            pid = str(row.get("player_id")).strip()
            ach = achievements.get(pid, {})

            # -----------------------------
            # Initialize dynamic fields
            # -----------------------------
            player["ipl_teams"] = []

            player["Played IPL"] = False
            player["Played ODI"] = False
            player["Played Test"] = False
            player["Played T20I"] = False

            player["WC Wickets"] = 0
            player["World Cup Century"] = 0

            player["Played 100+ ODIs"] = False
            player["Played 100+ T20s"] = False
            player["Played 100+ Tests"] = False

            player["Former Captain"] = False
            player["Current Captain"] = False
            player["Vice Captain"] = False
            player["Led National Team"] = False
            player["Led IPL Team"] = False

            # -----------------------------
            # Apply achievements
            # -----------------------------
            for key, value in ach.items():
                key = key.strip().upper()

                # IPL teams
                if key == "IPL_TEAM" and value:
                    # value is now a list of teams
                    teams = value if isinstance(value, list) else [value]
                    for team_val in teams:
                        team = str(team_val).strip().upper()
                        canonical = IPL_TEAM_MAP.get(team)
                        if canonical and canonical not in player["ipl_teams"]:
                            player["ipl_teams"].append(canonical)
                    continue

                if key == "PLAYED_IPL":
                    player["Played IPL"] = bool(int(value))

                elif key == "PLAYED_ODI":
                    player["Played ODI"] = bool(int(value))

                elif key == "PLAYED_TEST":
                    player["Played Test"] = bool(int(value))

                elif key == "PLAYED_T20I":
                    player["Played T20I"] = bool(int(value))

                elif key == "WC_WICKETS":
                    player["WC Wickets"] = int(value)

                elif key == "WC_CENTURY":
                    player["World Cup Century"] = int(value)

                # leadership
                elif key in ("CAPTAIN", "WORLD_CUP_CAPTAIN", "T20_CAPTAIN", "ODI_CAPTAIN"):
                    player["Former Captain"] = True
                    player["Led National Team"] = True

                elif key == "IPL_CAPTAIN":
                    player["Led IPL Team"] = True

                # experience thresholds
                elif key == "ODI_MATCHES":
                    if int(value) >= 100:
                        player["Played 100+ ODIs"] = True

                elif key == "T20I_MATCHES":
                    if int(value) >= 100:
                        player["Played 100+ T20s"] = True

                elif key == "TEST_MATCHES":
                    if int(value) >= 100:
                        player["Played 100+ Tests"] = True

            players.append(player)

    return players
