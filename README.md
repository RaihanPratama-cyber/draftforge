# DraftForge

Fearless Draft organizer and macro scouting tool for League of Legends coaches, built for Cloud9 x JetBrains Sky's the Limit, Category 2 (LoL).

Coaches lose series in the draft room: a champion picked in game 1 is locked out under Fearless rules, comfort picks slip through bans, and comp weaknesses (all-AD, no engage) are spotted too late. DraftForge fixes that with three explainable engines:

- **Fearless series tracker**: records each game, enforces one champion per role and the fearless lockout, lists what is still available.
- **Composition scorer**: damage-mix balance, engage, scaling and early power with plain-language warnings and counter bonuses.
- **Macro scout**: first dragon/herald rates, average game length and comfort picks from match records, plus ranked pick recommendations against known enemy picks.

Original champion archetypes only, no Riot names or assets. Python standard library only.

## Run
```
python3 draftforge.py
python3 -m pytest tests/ -q
```

## JetBrains
Open the folder in PyCharm (the committed `.idea` config is the evidence the rules encourage). `.junie/guidelines.md` holds the Junie project guidelines. See `AI_SHOWCASE.md` for the AI workflow story.

## AI disclosure
AI assisted with brainstorming, drafting and code support. All code was reviewed, understood and tested by the entrant. The product itself contains no AI model.
