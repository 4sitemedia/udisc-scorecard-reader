import pytest
from bs4 import BeautifulSoup

from udisc_scorecard_reader import UDiscScorecardReader


@pytest.fixture
def udisc_object():
    return UDiscScorecardReader()

def parse_data(udisc_object):
    with open("tests/udisc_table.html", encoding="utf-8") as file:
        soup = BeautifulSoup(file.read(), "html.parser")

        udisc_object.parse_table_head(soup)
        udisc_object.parse_table_body(soup)

    return udisc_object


def test_is_instantiable(udisc_object):
    assert isinstance(udisc_object, UDiscScorecardReader)


def test_udisc_object(udisc_object):
    assert "course" in udisc_object.data
    assert "date" in udisc_object.data
    assert "location" in udisc_object.data
    assert "players" in udisc_object.data
    assert "scorecard_id" in udisc_object.data
    assert isinstance(udisc_object.data["course"]["holes"], list)
    assert isinstance(udisc_object.data["players"], list)


def test_parse_header(udisc_object):
    with open("tests/udisc_header.html", encoding="utf-8") as file:
        soup = BeautifulSoup(file.read(), "html.parser")

        udisc_object.parse_header(soup)

        assert udisc_object.data["course"]["layout"] == "Layout"
        assert (
            udisc_object.data["course"]["layout_url"]
            == "https://udisc.com/courses/disc-golf-course/layouts/42/layout"
        )
        assert udisc_object.data["course"]["name"] == "Disc Golf Course"
        assert (
            udisc_object.data["course"]["url"]
            == "https://udisc.com/courses/disc-golf-course"
        )
        assert udisc_object.data["date"] == "December 21, 2012 12:34 PM"
        assert udisc_object.data["location"] == "City, State"


def test_parse_table_head(udisc_object):
    with open("tests/udisc_table.html", encoding="utf-8") as file:
        soup = BeautifulSoup(file.read(), "html.parser")

        udisc_object.parse_table_head(soup)

        assert len(udisc_object.data["course"]["holes"]) == 18
        assert udisc_object.data["course"]["holes"][0]["number"] == "1"
        assert udisc_object.data["course"]["holes"][0]["par"] == 3
        assert udisc_object.data["course"]["holes"][9]["number"] == "10"
        assert udisc_object.data["course"]["holes"][9]["par"] == 6
        assert udisc_object.data["course"]["holes"][17]["number"] == "18"
        assert udisc_object.data["course"]["holes"][17]["par"] == 6
        assert udisc_object.data["course"]["par"] == 85


def test_parse_table_body(udisc_object):
    parse_data(udisc_object)

    assert len(udisc_object.data["players"]) == 5
    assert udisc_object.data["players"][0]["name"] == "Player One"
    assert udisc_object.data["players"][0]["place"] == "1"
    assert udisc_object.data["players"][0]["username"] == "@player1"
    assert udisc_object.data["players"][0]["doubles"] == False
    assert udisc_object.data["players"][0]["valid"] == True
    assert len(udisc_object.data["players"][0]["scores"]) == 18
    assert udisc_object.data["players"][0]["scores"][0]["hole"] == "1"
    assert udisc_object.data["players"][0]["scores"][0]["score"] == 2
    assert udisc_object.data["players"][0]["scores"][9]["hole"] == "10"
    assert udisc_object.data["players"][0]["scores"][9]["score"] == 5
    assert udisc_object.data["players"][0]["scores"][17]["hole"] == "18"
    assert udisc_object.data["players"][0]["scores"][17]["score"] == 3
    assert udisc_object.data["players"][0]["final_score"] == "-22"
    assert udisc_object.data["players"][0]["total_score"] == 63

    assert udisc_object.data["players"][1]["name"] == "Player Two"
    assert udisc_object.data["players"][1]["place"] == "2"
    assert udisc_object.data["players"][1]["username"] == "@player2"
    assert udisc_object.data["players"][1]["doubles"] == False
    assert udisc_object.data["players"][1]["valid"] == True
    assert len(udisc_object.data["players"][1]["scores"]) == 18
    assert udisc_object.data["players"][1]["scores"][0]["hole"] == "1"
    assert udisc_object.data["players"][1]["scores"][0]["score"] == 3
    assert udisc_object.data["players"][1]["scores"][9]["hole"] == "10"
    assert udisc_object.data["players"][1]["scores"][9]["score"] == 6
    assert udisc_object.data["players"][1]["scores"][17]["hole"] == "18"
    assert udisc_object.data["players"][1]["scores"][17]["score"] == 6
    assert udisc_object.data["players"][1]["final_score"] == "0"
    assert udisc_object.data["players"][1]["total_score"] == 85

    assert udisc_object.data["players"][2]["name"] == "Player Three"
    assert udisc_object.data["players"][2]["place"] == "3"
    assert udisc_object.data["players"][2]["username"] == "@player3"
    assert udisc_object.data["players"][2]["doubles"] == False
    assert udisc_object.data["players"][2]["valid"] == True
    assert len(udisc_object.data["players"][2]["scores"]) == 18
    assert udisc_object.data["players"][2]["scores"][0]["hole"] == "1"
    assert udisc_object.data["players"][2]["scores"][0]["score"] == 4
    assert udisc_object.data["players"][2]["scores"][9]["hole"] == "10"
    assert udisc_object.data["players"][2]["scores"][9]["score"] == 5
    assert udisc_object.data["players"][2]["scores"][17]["hole"] == "18"
    assert udisc_object.data["players"][2]["scores"][17]["score"] == 7
    assert udisc_object.data["players"][2]["final_score"] == "+10"
    assert udisc_object.data["players"][2]["total_score"] == 95

def test_parse_table_body_invalid_player(udisc_object):
    parse_data(udisc_object)

    assert udisc_object.data["players"][3]["name"] == "Player Four"
    assert udisc_object.data["players"][3]["place"] == "4"
    assert udisc_object.data["players"][3]["username"] == "@player4"
    assert udisc_object.data["players"][3]["doubles"] == False
    assert udisc_object.data["players"][3]["valid"] == False
    assert len(udisc_object.data["players"][3]["scores"]) == 18
    assert udisc_object.data["players"][3]["scores"][0]["hole"] == "1"
    assert udisc_object.data["players"][3]["scores"][0]["score"] == 0
    assert udisc_object.data["players"][3]["scores"][9]["hole"] == "10"
    assert udisc_object.data["players"][3]["scores"][9]["score"] == 0
    assert udisc_object.data["players"][3]["scores"][17]["hole"] == "18"
    assert udisc_object.data["players"][3]["scores"][17]["score"] == 0
    assert udisc_object.data["players"][3]["final_score"] == "-"
    assert udisc_object.data["players"][3]["total_score"] == 0

def test_parse_table_body_doubles(udisc_object):
    parse_data(udisc_object)

    assert udisc_object.data["players"][4]["name"] == "Doubles Team"
    assert udisc_object.data["players"][4]["place"] == "5"
    assert udisc_object.data["players"][4]["username"] == ""
    assert udisc_object.data["players"][4]["doubles"] == True
    assert udisc_object.data["players"][4]["valid"] == True
    assert len(udisc_object.data["players"][4]["scores"]) == 18
    assert udisc_object.data["players"][4]["scores"][0]["hole"] == "1"
    assert udisc_object.data["players"][4]["scores"][0]["score"] == 2
    assert udisc_object.data["players"][4]["scores"][9]["hole"] == "10"
    assert udisc_object.data["players"][4]["scores"][9]["score"] == 3
    assert udisc_object.data["players"][4]["scores"][17]["hole"] == "18"
    assert udisc_object.data["players"][4]["scores"][17]["score"] == 3
    assert udisc_object.data["players"][4]["final_score"] == "-9"
    assert udisc_object.data["players"][4]["total_score"] == 45

@pytest.mark.parametrize(
    "url",
    [
        "https://udisc.com/scorecards/scorecard_TEST_SCORECARD_ID",
        "https://www.udisc.com/scorecards/scorecard_TEST_SCORECARD_ID",
        "https://udisc.com/scorecards/scorecard_TEST_SCORECARD_ID?parameter=value",
    ],
)
def test_valid_url(udisc_object, url):
    udisc_object.validate_url(url)

    assert udisc_object.url == url
    assert udisc_object.data["scorecard_id"] == "TEST_SCORECARD_ID"


@pytest.mark.parametrize(
    "url",
    [
        "",
        "https://udisc/scorecards/scorecard_TEST_SCORECARD_ID",
        "https://udisc.com/scorecard/scorecard_TEST_SCORECARD_ID",
        "https://udisc.com/scorecards/scorecard_TEST_SCORECARD_ID/",
        "https://udisc.com/scorecard_TEST_SCORECARD_ID",
    ],
)
def test_invalid_url(udisc_object, url):
    with pytest.raises(ValueError):
        udisc_object.validate_url(url)
