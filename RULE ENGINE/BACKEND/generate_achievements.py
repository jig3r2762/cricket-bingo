"""
Auto-generate achievements for all players based on their profile.
"""
import csv

# Known IPL team mappings for famous players
IPL_PLAYER_TEAMS = {
    "Sachin Tendulkar": ["MI"],
    "Virender Sehwag": ["DC", "PBKS"],
    "Sourav Ganguly": ["KKR"],
    "Rahul Dravid": ["RCB", "RR"],
    "MS Dhoni": ["CSK"],
    "Virat Kohli": ["RCB"],
    "Rohit Sharma": ["MI"],
    "Yuvraj Singh": ["PBKS", "RCB", "SRH", "MI"],
    "Harbhajan Singh": ["MI", "CSK"],
    "Zaheer Khan": ["MI", "RCB"],
    "Anil Kumble": ["RCB"],
    "Gautam Gambhir": ["KKR"],
    "Suresh Raina": ["CSK", "GT"],
    "Ravindra Jadeja": ["CSK", "RR"],
    "Ravichandran Ashwin": ["CSK", "PBKS", "RR"],
    "Shikhar Dhawan": ["SRH", "PBKS"],
    "KL Rahul": ["PBKS", "LSG"],
    "Hardik Pandya": ["MI", "GT"],
    "Rishabh Pant": ["DC"],
    "Jasprit Bumrah": ["MI"],
    "Mohammed Shami": ["PBKS", "GT"],
    "Bhuvneshwar Kumar": ["SRH"],
    "Ishant Sharma": ["DC", "SRH"],
    "Ajinkya Rahane": ["RR", "DC"],
    "Cheteshwar Pujara": ["RCB", "CSK"],
    "Shreyas Iyer": ["DC", "KKR"],
    "Ishan Kishan": ["MI"],
    "Kuldeep Yadav": ["KKR", "DC"],
    "Yuzvendra Chahal": ["RCB", "RR"],
    "Dinesh Karthik": ["KKR", "RCB"],
    "Suryakumar Yadav": ["MI"],
    "Prithvi Shaw": ["DC"],
    "Shubman Gill": ["KKR", "GT"],
    "Shane Warne": ["RR"],
    "Ricky Ponting": ["MI"],
    "Adam Gilchrist": ["PBKS"],
    "Brett Lee": ["KKR"],
    "Glenn Maxwell": ["PBKS", "RCB"],
    "David Warner": ["SRH"],
    "Steve Smith": ["RR", "DC"],
    "Pat Cummins": ["KKR", "SRH"],
    "Mitchell Starc": ["RCB"],
    "Mitchell Marsh": ["DC", "SRH"],
    "Travis Head": ["SRH"],
    "Kevin Pietersen": ["RCB"],
    "Eoin Morgan": ["KKR"],
    "Jos Buttler": ["RR"],
    "Ben Stokes": ["RR", "CSK"],
    "Jonny Bairstow": ["SRH", "PBKS"],
    "Moeen Ali": ["RCB", "CSK"],
    "Sam Curran": ["PBKS", "CSK"],
    "Jofra Archer": ["RR", "MI"],
    "Liam Livingstone": ["PBKS"],
    "AB de Villiers": ["RCB"],
    "Jacques Kallis": ["KKR", "RCB"],
    "Hashim Amla": ["PBKS"],
    "Faf du Plessis": ["CSK", "RCB"],
    "Quinton de Kock": ["MI", "LSG"],
    "David Miller": ["PBKS", "GT"],
    "Kagiso Rabada": ["DC", "GT", "PBKS"],
    "Anrich Nortje": ["DC"],
    "Chris Gayle": ["KKR", "RCB", "PBKS"],
    "Kieron Pollard": ["MI"],
    "Dwayne Bravo": ["MI", "CSK"],
    "Andre Russell": ["KKR"],
    "Sunil Narine": ["KKR"],
    "Nicholas Pooran": ["SRH", "PBKS", "LSG"],
    "Brendon McCullum": ["KKR", "CSK"],
    "Kane Williamson": ["SRH", "GT"],
    "Ross Taylor": ["RCB", "RR", "PBKS"],
    "Trent Boult": ["MI", "RR"],
    "Tim Southee": ["CSK", "RCB", "KKR"],
    "Mitchell Santner": ["CSK"],
    "Kumar Sangakkara": ["SRH", "KKR"],
    "Mahela Jayawardene": ["PBKS", "KKR", "MI"],
    "Lasith Malinga": ["MI"],
    "Muttiah Muralitharan": ["CSK"],
    "Wanindu Hasaranga": ["RCB"],
    "Rashid Khan": ["SRH", "GT"],
    "Mohammad Nabi": ["SRH", "KKR"],
    "Mujeeb Ur Rahman": ["PBKS", "SRH"],
    "Shakib Al Hasan": ["KKR", "SRH"],
    "Mustafizur Rahman": ["SRH", "MI", "RR", "CSK"],
}

# Players from pre-T20 era
PRE_T20_ERA = {
    "Sir Don Bradman", "Allan Border", "Steve Waugh", "Mark Waugh",
    "Ian Botham", "Geoffrey Boycott", "David Gower",
    "Sunil Gavaskar", "Kapil Dev", "Sachin Tendulkar",
    "Viv Richards", "Malcolm Marshall", "Brian Lara",
    "Wasim Akram", "Waqar Younis", "Imran Khan", "Javed Miandad",
    "Richard Hadlee", "Curtly Ambrose", "Courtney Walsh",
}

def generate_achievements():
    players = []
    with open("GameData/players_master_v1.csv", newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            players.append(row)

    # Read existing achievements
    existing = {}
    try:
        with open("GameData/player_achievements_1.csv", newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            for row in reader:
                pid = row["player_id"]
                if pid not in existing:
                    existing[pid] = set()
                existing[pid].add((row["achievement"], row["value"]))
    except FileNotFoundError:
        pass

    new_records = []

    for player in players:
        pid = player["player_id"]
        name = player["name"]
        is_active = player.get("is_active", "0") == "1"

        player_existing = existing.get(pid, set())
        existing_keys = {ach[0] for ach in player_existing}

        # Keep existing records
        for ach, val in player_existing:
            new_records.append((pid, ach, val))

        # Add PLAYED_ODI for all international players
        if "PLAYED_ODI" not in existing_keys:
            new_records.append((pid, "PLAYED_ODI", "1"))

        # Add PLAYED_TEST for most players
        if "PLAYED_TEST" not in existing_keys:
            new_records.append((pid, "PLAYED_TEST", "1"))

        # Add PLAYED_T20I for modern players (not pre-T20 era)
        if "PLAYED_T20I" not in existing_keys:
            if name not in PRE_T20_ERA:
                new_records.append((pid, "PLAYED_T20I", "1"))

        # Add IPL achievements
        if name in IPL_PLAYER_TEAMS:
            if "PLAYED_IPL" not in existing_keys:
                new_records.append((pid, "PLAYED_IPL", "1"))

            teams = IPL_PLAYER_TEAMS[name]
            for team in teams:
                team_exists = any(
                    ach == "IPL_TEAM" and val.upper() == team.upper()
                    for ach, val in player_existing
                )
                if not team_exists:
                    new_records.append((pid, "IPL_TEAM", team))

        # Add match count estimates for legends
        if not is_active:
            if "ODI_MATCHES" not in existing_keys:
                if name in ["Sachin Tendulkar", "Ricky Ponting", "Kumar Sangakkara",
                           "Mahela Jayawardene", "Rahul Dravid", "Sourav Ganguly",
                           "MS Dhoni", "Virat Kohli", "Rohit Sharma",
                           "Brian Lara", "Chris Gayle", "Shahid Afridi",
                           "Muttiah Muralitharan", "Wasim Akram", "Inzamam-ul-Haq"]:
                    new_records.append((pid, "ODI_MATCHES", "200"))

            if "TEST_MATCHES" not in existing_keys:
                if name in ["Sachin Tendulkar", "Ricky Ponting", "Jacques Kallis",
                           "Rahul Dravid", "Allan Border", "Steve Waugh",
                           "Alastair Cook", "Kumar Sangakkara"]:
                    new_records.append((pid, "TEST_MATCHES", "150"))

    # Write new file
    with open("GameData/player_achievements_complete.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["player_id", "achievement", "value"])
        new_records.sort(key=lambda x: (int(x[0]), x[1]))
        for record in new_records:
            writer.writerow(record)

    print(f"Generated {len(new_records)} achievement records for {len(players)} players")

    # Show Sehwag sample
    sehwag_records = [r for r in new_records if r[0] == "146"]
    print(f"\nSehwag achievements ({len(sehwag_records)}):")
    for r in sehwag_records:
        print(f"  {r[1]}: {r[2]}")

if __name__ == "__main__":
    generate_achievements()
