from Game.rule_base import Rule

RULES = [

    # ---------------- PLAYER ROLE ----------------
    Rule("batsman", "Batsman", "is_batsman", "==", True, "EASY"),
    Rule("bowler", "Bowler", "is_bowler", "==", True, "EASY"),
    Rule("all_rounder", "All-Rounder", "is_allrounder", "==", True, "EASY"),
    Rule("wicket_keeper", "Wicket-Keeper", "is_wicket_keeper", "==", True, "MEDIUM"),

    # ---------------- HAND & STYLE ----------------
    Rule("right_hand", "Right-Hand Batsman", "right_hand_bat", "==", True, "MEDIUM"),
    Rule("left_hand", "Left-Hand Batsman", "left_hand_bat", "==", True, "MEDIUM"),

    Rule("right_arm_fast", "Right-Arm Fast", "right_arm_fast", "==", True, "MEDIUM"),
    Rule("left_arm_fast", "Left-Arm Fast", "left_arm_fast", "==", True, "MEDIUM"),
    Rule("off_spin", "Off Spinner", "off_spinner", "==", True, "MEDIUM"),
    Rule("leg_spin", "Leg Spinner", "leg_spinner", "==", True, "MEDIUM"),

    # ---------------- COUNTRY ----------------
    Rule("india", "India", "country", "==", "INDIA", "EASY"),
    Rule("australia", "Australia", "country", "==", "AUSTRALIA", "EASY"),
    Rule("england", "England", "country", "==", "ENGLAND", "EASY"),
    Rule("pakistan", "Pakistan", "country", "==", "PAKISTAN", "EASY"),
    Rule("south_africa", "South Africa", "country", "==", "SOUTH AFRICA", "MEDIUM"),
    Rule("new_zealand", "New Zealand", "country", "==", "NEW ZEALAND", "MEDIUM"),
    Rule("sri_lanka", "Sri Lanka", "country", "==", "SRI LANKA", "MEDIUM"),
    Rule("bangladesh", "Bangladesh", "country", "==", "BANGLADESH", "MEDIUM"),
    Rule("afghanistan", "Afghanistan", "country", "==", "AFGHANISTAN", "MEDIUM"),

    # ---------------- FORMAT ----------------
    Rule("played_test", "Played Test", "Played Test", "==", True, "MEDIUM"),
    Rule("played_odi", "Played ODI", "Played ODI", "==", True, "EASY"),
    Rule("played_t20i", "Played T20I", "Played T20I", "==", True, "EASY"),

    Rule("played_100_odi", "Played 100+ ODIs", "played_100_odi", "==", True, "MEDIUM"),
    Rule("played_100_t20", "Played 100+ T20s", "played_100_t20", "==", True, "MEDIUM"),
    Rule("played_100_test", "Played 100+ Tests", "played_100_test", "==", True, "MEDIUM"),

    # ---------------- IPL ----------------
    Rule("played_ipl", "Played IPL", "Played IPL", "==", True, "EASY"),
    Rule("mi", "MI", "ipl_teams", "in", "MI", "MEDIUM"),
    Rule("csk", "CSK", "ipl_teams", "in", "CSK", "MEDIUM"),
    Rule("rcb", "RCB", "ipl_teams", "in", "RCB", "MEDIUM"),
    Rule("kkr", "KKR", "ipl_teams", "in", "KKR", "MEDIUM"),
    Rule("rr", "RR", "ipl_teams", "in", "RR", "MEDIUM"),
    Rule("srh", "SRH", "ipl_teams", "in", "SRH", "MEDIUM"),
    Rule("pbks", "PBKS", "ipl_teams", "in", "PBKS", "MEDIUM"),
    Rule("gt", "GT", "ipl_teams", "in", "GT", "MEDIUM"),
    Rule("lsg", "LSG", "ipl_teams", "in", "LSG", "MEDIUM"),
    Rule("dc", "DC", "ipl_teams", "in", "DC", "MEDIUM"),

    # ---------------- WORLD CUP ----------------
    Rule("wc_century", "World Cup Century", "World Cup Century", ">", 0, "HARD"),
    Rule("wc_wickets", "WC Wickets", "WC Wickets", ">", 0, "MEDIUM"),
]
