import requests
from bs4 import BeautifulSoup
import csv

BASE = "https://www.howstat.com/Cricket/Statistics/IPL/"

def fetch_table(url):
    r = requests.get(url)
    soup = BeautifulSoup(r.text, "html.parser")
    return soup.find("table", {"class": "TableLined"})


# -------------------------------------------------
# 1. IPL PLAYER LIST
# -------------------------------------------------
def scrape_players():
    url = BASE + "PlayerList.asp"
    table = fetch_table(url)

    rows = table.find_all("tr")
    data = []

    for row in rows[1:]:
        cols = row.find_all("td")
        if len(cols) < 2:
            continue

        name = cols[0].text.strip()
        teams = cols[1].text.strip()

        data.append([name, teams])

    with open("ipl_players.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["player_name", "teams"])
        writer.writerows(data)

    print("✅ IPL players saved")


# -------------------------------------------------
# 2. IPL WINNERS
# -------------------------------------------------
def scrape_winners():
    url = BASE + "SeriesList.asp"
    table = fetch_table(url)

    rows = table.find_all("tr")
    data = []

    for row in rows[1:]:
        cols = row.find_all("td")
        if len(cols) < 4:
            continue

        season = cols[0].text.strip()
        winner = cols[3].text.strip()

        data.append([season, winner])

    with open("ipl_winners.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["season", "winner"])
        writer.writerows(data)

    print("✅ IPL winners saved")


# -------------------------------------------------
# 3. IPL CAPTAINS
# -------------------------------------------------
def scrape_captains():
    url = BASE + "CaptaincyPerformance.asp"
    table = fetch_table(url)

    rows = table.find_all("tr")
    data = []

    for row in rows[1:]:
        cols = row.find_all("td")
        if len(cols) < 5:
            continue

        player = cols[0].text.strip()
        teams = cols[1].text.strip()
        matches = cols[2].text.strip()
        wins = cols[3].text.strip()

        data.append([player, teams, matches, wins])

    with open("ipl_captains.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["player_name", "teams", "matches", "wins"])
        writer.writerows(data)

    print("✅ IPL captains saved")


# -------------------------------------------------
# 4. IPL WICKET AGGREGATES
# -------------------------------------------------
def scrape_wickets():
    url = BASE + "BowlingBestAgg.asp"
    response = requests.get(url)
    soup = BeautifulSoup(response.text, "html.parser")

    tables = soup.find_all("table")

    if not tables:
        print("❌ No tables found on page")
        return

    table = tables[0]  # first data table

    rows = table.find_all("tr")
    data = []

    for row in rows[1:]:
        cols = row.find_all("td")
        if len(cols) < 7:
            continue

        player = cols[0].text.strip()
        wickets = cols[6].text.strip()

        data.append([player, wickets])

    with open("ipl_wickets.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["player_name", "wickets"])
        writer.writerows(data)

    print("✅ IPL wickets saved")



# -------------------------------------------------
# 5. IPL BATTING (50s / 100s)
# -------------------------------------------------
def scrape_batting():
    url = BASE + "Batting50Plus.asp"
    table = fetch_table(url)

    rows = table.find_all("tr")
    data = []

    for row in rows[1:]:
        cols = row.find_all("td")
        if len(cols) < 9:
            continue

        player = cols[1].text.strip()
        runs = cols[6].text.strip()
        hundreds = cols[7].text.strip()
        fifties = cols[8].text.strip()

        data.append([player, runs, hundreds, fifties])

    with open("ipl_batting_milestones.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["player_name", "runs", "hundreds", "fifties"])
        writer.writerows(data)

    print("✅ IPL batting milestones saved")


# ================= RUN ALL ==================
if __name__ == "__main__":
    scrape_players()
    scrape_winners()
    scrape_captains()
    scrape_wickets()
    scrape_batting()
