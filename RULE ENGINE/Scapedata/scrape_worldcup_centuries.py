import requests
from bs4 import BeautifulSoup
import csv

URL = "https://www.howstat.com/Cricket/Statistics/WorldCup/BattingHundreds_T20.asp"

print("Fetching World Cup centuries data...")

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

table = soup.find("table", {"class": "TableLined"})

if not table:
    print("❌ Could not find data table")
    exit()

rows = table.find_all("tr")

records = []

for row in rows[1:]:  # skip header
    cols = row.find_all("td")
    if len(cols) < 7:
        continue

    player = cols[0].text.strip()
    country = cols[1].text.strip()
    hundreds = cols[6].text.strip()

    records.append([
        player,
        country,
        "ODI",
        "World Cup Century",
        hundreds
    ])

# Save CSV
filename = "worldcup_t20_century_players.csv"
with open(filename, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "player_name",
        "country",
        "format",
        "achievement",
        "count"
    ])
    writer.writerows(records)

print(f"✅ Saved {len(records)} records to {filename}")
