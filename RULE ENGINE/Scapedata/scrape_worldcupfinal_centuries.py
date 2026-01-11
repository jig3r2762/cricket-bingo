import requests
from bs4 import BeautifulSoup
import csv

URL = "https://www.howstat.com/Cricket/Statistics/WorldCup/Batting100Final.asp"

print("Fetching World Cup Final century data...")

response = requests.get(URL)
soup = BeautifulSoup(response.text, "html.parser")

table = soup.find("table", {"class": "TableLined"})

if not table:
    print("❌ Table not found")
    exit()

rows = table.find_all("tr")

records = []

for row in rows[1:]:  # skip header
    cols = row.find_all("td")
    if len(cols) < 6:
        continue

    player = cols[0].text.strip()
    country = cols[1].text.strip()
    runs = cols[2].text.strip()
    match_date = cols[3].text.strip()
    opponent = cols[4].text.strip()
    ground = cols[5].text.strip()

    records.append([
        player,
        country,
        "ODI",
        "World Cup Final Century",
        runs,
        match_date,
        opponent,
        ground
    ])

# Save CSV
filename = "worldcup_final_centuries.csv"
with open(filename, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "player_name",
        "country",
        "format",
        "achievement",
        "runs",
        "match_date",
        "opponent",
        "ground"
    ])
    writer.writerows(records)

print(f"✅ Saved {len(records)} records to {filename}")
