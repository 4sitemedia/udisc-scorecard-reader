# UDisc Scorecard Reader

A UDisc scorecard parser to get course and player data from scorecard URLs.

The scorecard URL can be found in the UDisc app by opening the desired scorecard and finding the `Share with CardCast` option in the top right menu.\
Copy the `Sharing link` and then use it with the UDiscScorecardReader parser.

### Disclaimers

1. This software is provided "as is" without warranty of any kind. Use at your own risk.
2. The parser is fragile and will break if UDisc changes the HTML layout of their scorecards. Should this occur it will be updated if feasible.
3. It has been tested on a limited number of scorecards and may not work for everything.


## Example Usage

```
import pprint

from src.udisc_scorecard_reader import UDiscScorecardReader

udisc = UDiscScorecardReader()
udisc.parse("https://udisc.com/scorecards/scorecard_SCORECARD_ID")

pprint.pp(udisc.data)
```

The shape of the resulting dictionary is:

```
{
    "scorecard_id": "SCORECARD_ID",
    "course": {
        "name": "Disc Golf Course Name",
        "url": "https://udisc.com/courses/disc-golf-course",
        "layout": "Layout",
        "layout_url": "https://udisc.com/courses/disc-golf-course/layouts/42/layout",
        "holes": [
            {"number": "1", "par": 3},
            ...
        ],
        "par": 66,
    },
    "date": "Dec 21, 2012 12:34 PM",
    "location": "City, Sate",
    "players": [
        {
            "name": "Player One",
            "username": "@player1",
            "doubles": False,
            "valid": True,
            "scores": [
                {
                    "hole": "1",
                    "score": 4,
                }
                ...
            ],
            "place": "1",
            "final_score": "+2",
            "total_score": 68,
        },
        ...
    ],
}
```

## Bugs / Issues

Please submit any issues on github: https://github.com/4sitemedia/udisc-scorecard-reader/issues

## Testing

The unit tests use a simplified version of the scorecard HTML. They can be run with Docker.

```
sudo docker build -t udisc . && sudo docker run -it --rm --name udisc udisc
```
