def normalize_player(row):
    """
    Normalize a player row from master_v1.csv
    Returns a dictionary ready for rule evaluation.
    """

    # ----------------------------
    # Base identity
    # ----------------------------
    player = {
        "player_id": row.get("player_id"),
        "name": row.get("name") or "Unknown",
        "country": (row.get("country") or "").strip().upper(),

        # base containers
        "ipl_teams": [],
    }

    # ----------------------------
    # Batting hand
    # ----------------------------
    batting = (row.get("batting_hand") or "").upper()

    player["right_hand_bat"] = batting == "RIGHT"
    player["left_hand_bat"] = batting == "LEFT"

    # ----------------------------
    # Bowling type normalization
    # ----------------------------
    bowling = (row.get("bowling_type") or "").upper()

    # Initialize all bowling flags to False
    player["right_arm_fast"] = False
    player["left_arm_fast"] = False
    player["off_spinner"] = False
    player["leg_spinner"] = False

    # Skip if no bowling type
    if bowling and bowling != "NONE":
        # Fast bowlers (any FAST variant: FAST, FAST_MEDIUM, MEDIUM_FAST)
        if "FAST" in bowling:
            if "LEFT" in bowling:
                player["left_arm_fast"] = True
            else:  # RIGHT or no arm specified (defaults to right)
                player["right_arm_fast"] = True
        
        # Spinners
        # Leg spin: LEG, WRIST, BREAK
        if "LEG" in bowling or "WRIST" in bowling or "BREAK" in bowling:
            player["leg_spinner"] = True
        # Off spin: OFF, ORTHODOX
        elif "OFF" in bowling or "ORTHODOX" in bowling:
            player["off_spinner"] = True

    # ----------------------------
    # Role normalization
    # ----------------------------
    role = (row.get("role") or "").upper()

    player["is_batsman"] = role == "BATSMAN"
    player["is_bowler"] = role == "BOWLER"
    player["is_allrounder"] = role == "ALL_ROUNDER"
    player["is_wicket_keeper"] = role in ("WICKETKEEPER", "WICKET_KEEPER", "WICKET-KEEPER")

    # ----------------------------
    # Active / retired
    # ----------------------------
    is_active = str(row.get("is_active", "0")) == "1"
    player["Active Player"] = is_active
    player["Retired Player"] = not is_active

    # ----------------------------
    # Format flags (default false — filled later via achievements)
    # ----------------------------
    player["Played IPL"] = False
    player["Played ODI"] = False
    player["Played Test"] = False
    player["Played T20I"] = False

    # ----------------------------
    # Career milestones
    # ----------------------------
    player["WC Wickets"] = 0
    player["World Cup Century"] = 0

    player["Played 100+ ODIs"] = False
    player["Played 100+ T20s"] = False
    player["Played 100+ Tests"] = False

    # ----------------------------
    # Leadership
    # ----------------------------
    player["Former Captain"] = False
    player["Current Captain"] = False
    player["Vice Captain"] = False
    player["Led National Team"] = False
    player["Led IPL Team"] = False

    return player
