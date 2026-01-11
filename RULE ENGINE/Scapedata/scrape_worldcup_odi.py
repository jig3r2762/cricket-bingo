import requests
from bs4 import BeautifulSoup
import csv

URL = "https://www.howstat.com/Cricket/Statistics/WorldCup/MatchListMenu_T20.asp"

print("Fetching World Cup data...")

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

# Find the main table
table = soup.find("table", {"class": "TableLined"})

if not table:
    print("❌ World Cup table not found")
    exit()

rows = table.find_all("tr")

world_cups = []

for row in rows[1:]:  # skip header row
    cols = row.find_all("td")
    if len(cols) < 3:
        continue

    year = cols[0].text.strip()
    matches = cols[1].text.strip()
    winner = cols[2].text.strip()

    world_cups.append([year, matches, winner])

# Save to CSV
filename = "world_cup_t20_winners.csv"
with open(filename, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(["year", "matches", "winner"])
    writer.writerows(world_cups)

print(f"✅ Saved {len(world_cups)} records to {filename}")
