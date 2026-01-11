import requests
from bs4 import BeautifulSoup
import csv

URL = "https://www.howstat.com/Cricket/Statistics/WorldCup/CaptaincyPerformance_T20.asp"

print("Fetching World Cup captaincy data...")

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

table = soup.find("table", {"class": "TableLined"})

if not table:
    print("❌ Captaincy table not found")
    exit()

rows = table.find_all("tr")

data = []

for row in rows[1:]:
    cols = row.find_all("td")
    if len(cols) < 5:
        continue

    captain = cols[0].text.strip()
    country = cols[1].text.strip()
    matches = cols[2].text.strip()
    wins = cols[3].text.strip()
    losses = cols[4].text.strip()

    data.append([
        captain,
        country,
        "ODI",
        "World Cup Captain",
        matches,
        wins,
        losses
    ])

filename = "worldcup_t20_captains.csv"
with open(filename, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "captain_name",
        "country",
        "format",
        "role",
        "matches",
        "wins",
        "losses"
    ])
    writer.writerows(data)

print(f"✅ Saved {len(data)} records to {filename}")
