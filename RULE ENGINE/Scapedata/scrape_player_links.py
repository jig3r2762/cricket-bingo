import requests
from bs4 import BeautifulSoup
import csv
from urllib.parse import urljoin
import re


#IND, AUS, ENG, PAK, SAF, SRL, NZL, BAN, AFG, ZIM, WIN
#BASE_URL = "https://www.howstat.com/Cricket/Statistics/Players/PlayerCountryList.asp?Country=WIN&Comp=W"

BASE_URL = "https://www.howstat.com/Cricket/Statistics/Players/"
PAGE_URL = BASE_URL + "PlayerCountryList.asp?Country=WIN&Comp=O"    

COUNTRY = "WIN"
FORMAT = "ODI"

print("Fetching player list...")

response = requests.get(PAGE_URL)
soup = BeautifulSoup(response.text, "html.parser")

table = soup.find("table", {"class": "TableLined"})

if not table:
    print("❌ Player table not found")
    exit()

players = []

for row in table.find_all("tr"):
    cols = row.find_all("td")
    if len(cols) < 4:
        continue

    # Player name + profile link
    link = cols[0].find("a")
    if not link:
        continue

    player_name = link.text.strip()
    profile_url = urljoin(BASE_URL, link["href"])

    # Career column (example: 2011-2015)
    career_text = cols[3].text.strip()

    career_start = ""
    career_end = ""

    match = re.match(r"(\d{4})-(\d{4})", career_text)
    if match:
        career_start = match.group(1)
        career_end = match.group(2)

    players.append([
        player_name,
        COUNTRY,
        FORMAT,
        career_start,
        career_end,
        profile_url
    ])

print(f"Found {len(players)} players")

# Save CSV
filename = "players_westindies_odi_clean.csv"
with open(filename, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow([
        "player_name",
        "country",
        "format",
        "career_start",
        "career_end",
        "profile_url"
    ])
    writer.writerows(players)

print(f"✅ Saved to {filename}")
