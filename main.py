import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

seasons = ["1819", "1920", "2021", "2122",
           "2223", "2324", "2425", "2526"]

columns = ["Date", "HomeTeam", "AwayTeam",
           "FTHG", "FTAG", "FTR"]

datasets = []

for season in seasons:
    df = pd.read_csv(f"data/{season}.csv")
    df = df[columns].copy()
    df["Season"] = season
    datasets.append(df)

matches = pd.concat(datasets, ignore_index=True)

matches["Date"] = pd.to_datetime(
    matches["Date"], dayfirst=True, format="mixed"
)

matches = matches.sort_values("Date").reset_index(drop=True)

outcomes = matches["FTR"].value_counts().reindex(["H", "D", "A"])

plt.bar(["Home Win", "Draw", "Away Win"], outcomes,
        color=["green", "orange", "blue"])

plt.title("Premier League Match Outcome Distribution")
plt.xlabel("Match Outcome")
plt.ylabel("Number of Matches")
plt.tight_layout()
plt.show()

home_avg = matches["FTHG"].mean()
away_avg = matches["FTAG"].mean()

print("\nAverage home goals:", home_avg)
print("Average away goals:", away_avg)

plt.bar(["Home Team", "Away Team"],
        [home_avg, away_avg],
        color=["green", "blue"])

plt.title("Average Goals Scored per Match")
plt.ylabel("Average Goals")
plt.tight_layout()
plt.show()

def calculate_form(history):
    recent = history[-5:]

    wins = 0
    goals_scored = 0
    goals_conceded = 0
    points = 0

    for game in recent:
        scored, conceded = game

        goals_scored += scored
        goals_conceded += conceded

        if scored > conceded:
            wins += 1
            points += 3
        elif scored == conceded:
            points += 1

    n = len(recent)

    return [
        wins / n,
        goals_scored / n,
        goals_conceded / n,
        points / n
    ]

history = [(2, 0), (0, 1), (3, 1), (1, 1), (2, 1)]

print(calculate_form(history))