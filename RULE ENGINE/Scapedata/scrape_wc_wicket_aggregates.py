import requests
from bs4 import BeautifulSoup
import csv

URL = "https://www.howstat.com/Cricket/Statistics/WorldCup/BowlingAggregates_T20.asp"

print("Fetching World Cup wicket aggregates...")

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

table = soup.find("table", {"class": "TableLined"})

if not table:
    print("❌ Table not found")
    exit()

rows = table.find_all("tr")

data = []

for row in rows[1:]:
    cols = row.find_all("td")
    if len(cols) < 8:
        continue

    player = cols[0].text.strip()
    country = cols[1].text.strip()
    matches = cols[2].text.strip()
    overs = cols[3].text.strip()
    maidens = cols[4].text.strip()
    runs = cols[5].text.strip()
    wickets = cols[6].text.strip()
    average = cols[7].text.strip()
    best = cols[8].text.strip() if len(cols) > 8 else ""

    data.append([
        player,
        country,
        "ODI",
        "World Cup Wicket Taker",
        matches,
        wickets,
        average,
        best
    ])

filename = "worldcup_t20_wicket_aggregates.csv"
with open(filename, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "player_name",
        "country",
        "format",
        "achievement",
        "matches",
        "wickets",
        "average",
        "best"
    ])
    writer.writerows(data)

print(f"✅ Saved {len(data)} records to {filename}")
