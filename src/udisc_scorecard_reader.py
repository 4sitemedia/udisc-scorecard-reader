import re
from urllib.parse import urlsplit

import requests
from bs4 import BeautifulSoup, Tag


class UDiscScorecardReader:
    def __init__(self):
        self.data = {
            "scorecard_id": "",
            "course": {
                "name": "",
                "url": "",
                "layout": "",
                "layout_url": "",
                "holes": [],
                "par": "",
            },
            "date": "",
            "location": "",
            "players": [],
        }
        self.url = None

    def parse(self, url):
        self.validate_url(url)

        soup = self.request()

        self.parse_header(soup)
        self.parse_table_head(soup)
        self.parse_table_body(soup)

    def parse_header(self, soup):
        self.data["course"]["name"] = soup.h1.string
        self.data["course"]["url"] = "https://udisc.com" + soup.h1.parent["href"]

        index = 0
        for element in soup.h1.parent.find_next_sibling("div").contents:
            if not isinstance(element, Tag):
                continue

            if index == 0:
                self.data["course"]["layout"] = element.a.string
                self.data["course"]["layout_url"] = (
                    "https://udisc.com" + element.a["href"]
                )
            elif index == 1:
                self.data["date"] = element.span.string
            elif index == 2:
                self.data["location"] = element.a.string

            index += 1

    def parse_table_head(self, soup):
        cell_index = 0
        holes = []

        for cell in soup.table.thead.tr:
            if not isinstance(cell, Tag):
                continue

            if cell_index > 1:
                container_index = 0
                hole = {}

                for container in cell.div.div:
                    if not isinstance(container, Tag):
                        continue

                    if container_index == 0:
                        hole["number"] = container.string
                    elif container_index == 2:
                        hole["par"] = int(container.string) if container.string.isnumeric() else 0

                    container_index += 1

                holes.append(hole)

            cell_index += 1

        total = holes.pop()

        self.data["course"]["holes"] = holes
        self.data["course"]["par"] = total["par"]

    def parse_table_body(self, soup):
        for row in soup.table.tbody.children:
            if not isinstance(row, Tag):
                continue

            cell_index = 0
            player = {
                "name": "",
                "username": "",
                "doubles": True,
                "valid": True,
                "scores": [],
            }

            for cell in row.children:
                if not isinstance(cell, Tag):
                    continue

                if cell_index == 0:
                    player["place"] = cell.string
                elif cell_index == 1:
                    user = cell.find_all("div", {"class": "truncate"})

                    if 1 <= len(user):
                        player["name"] = user[0].string.strip()

                    if 2 <= len(user):
                        player["doubles"] = False
                        for element in user[1].stripped_strings:
                            player["username"] += element
                elif cell_index - 2 == len(self.data["course"]["holes"]):
                    for total_index, element in enumerate(cell.stripped_strings):
                        if total_index == 0:
                            player["final_score"] = element
                        elif total_index == 2:
                            player["total_score"] = int(element) if element.isnumeric() else 0
                elif cell_index > 1:
                    score = {
                        "hole": self.data["course"]["holes"][cell_index - 2][
                            "number"
                        ],
                        "score": int(cell.span.string) if cell.span.string.isnumeric() else 0,
                    }

                    if score["score"] == 0:
                        player["valid"] = False

                    player["scores"].append(score)

                cell_index += 1

            self.data["players"].append(player)

    def request(self):
        response = requests.get(self.url)

        return BeautifulSoup(response.text, "html.parser")

    def validate_url(self, url):
        pieces = urlsplit(url)
        matches = re.findall(r"^/scorecards/scorecard_([\w]+)$", pieces.path)

        if not pieces.netloc.endswith("udisc.com") or len(matches) != 1:
            raise ValueError("Invalid UDisc URL")

        self.url = url
        self.data["scorecard_id"] = matches[0]
