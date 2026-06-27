import os
import pandas as pd
import matplotlib.pyplot as plt
from sqlalchemy import create_engine

# ---------------------------------------------------
# PostgreSQL Connection
# ---------------------------------------------------

engine = create_engine(
    "postgresql+psycopg2://postgres:GUNWANT45@localhost:5432/football_analytics"
)

os.makedirs("charts", exist_ok=True)

print("=" * 60)
print("GENERATING ANALYTICS CHARTS")
print("=" * 60)

# ---------------------------------------------------
# Chart 1 : Top Scoring Teams
# ---------------------------------------------------

query1 = """
SELECT
t.team_long_name,
SUM(
CASE
WHEN m.home_team_api_id=t.team_api_id
THEN m.home_team_goal
ELSE m.away_team_goal
END
) AS goals
FROM team t
JOIN match m
ON t.team_api_id IN (m.home_team_api_id,m.away_team_api_id)
GROUP BY t.team_long_name
ORDER BY goals DESC
LIMIT 10;
"""

df = pd.read_sql(query1, engine)

plt.figure(figsize=(10,6))
plt.bar(df["team_long_name"], df["goals"])
plt.title("Top 10 Highest Scoring Teams")
plt.xticks(rotation=45, ha="right")
plt.ylabel("Goals")
plt.tight_layout()
plt.savefig("charts/top_scoring_teams.png", dpi=300)
plt.close()

print("✓ Chart 1 Saved")

# ---------------------------------------------------
# Chart 2 : Matches per League
# ---------------------------------------------------

query2 = """
SELECT
l.name,
COUNT(*) AS matches
FROM match m
JOIN league l
ON m.league_id=l.id
GROUP BY l.name
ORDER BY matches DESC;
"""

df = pd.read_sql(query2, engine)

plt.figure(figsize=(10,6))
plt.bar(df["name"], df["matches"])
plt.title("Matches per League")
plt.xticks(rotation=45, ha="right")
plt.ylabel("Matches")
plt.tight_layout()
plt.savefig("charts/matches_per_league.png", dpi=300)
plt.close()

print("✓ Chart 2 Saved")

# ---------------------------------------------------
# Chart 3 : Home Wins by League
# ---------------------------------------------------

query3 = """
SELECT
l.name,
ROUND(
100.0 *
SUM(
CASE
WHEN home_team_goal>away_team_goal
THEN 1
ELSE 0
END
)/COUNT(*),2
) AS home_win_percentage
FROM match m
JOIN league l
ON m.league_id=l.id
GROUP BY l.name
ORDER BY home_win_percentage DESC;
"""

df = pd.read_sql(query3, engine)

plt.figure(figsize=(10,6))
plt.bar(df["name"], df["home_win_percentage"])
plt.title("Home Win Percentage")
plt.xticks(rotation=45, ha="right")
plt.ylabel("Win %")
plt.tight_layout()
plt.savefig("charts/home_win_percentage.png", dpi=300)
plt.close()

print("✓ Chart 3 Saved")

# ---------------------------------------------------
# Chart 4 : Matches Per Season
# ---------------------------------------------------

query4 = """
SELECT
season,
COUNT(*) AS matches
FROM match
GROUP BY season
ORDER BY season;
"""

df = pd.read_sql(query4, engine)

plt.figure(figsize=(8,5))
plt.plot(df["season"], df["matches"], marker="o")
plt.title("Matches Per Season")
plt.xticks(rotation=45)
plt.ylabel("Matches")
plt.tight_layout()
plt.savefig("charts/matches_per_season.png", dpi=300)
plt.close()

print("✓ Chart 4 Saved")

# ---------------------------------------------------
# Chart 5 : Goals Distribution
# ---------------------------------------------------

query5 = """
SELECT
(home_team_goal+away_team_goal) AS total_goals
FROM match;
"""

df = pd.read_sql(query5, engine)

plt.figure(figsize=(8,5))
plt.hist(df["total_goals"], bins=15)
plt.title("Goals Distribution")
plt.xlabel("Goals")
plt.ylabel("Frequency")
plt.tight_layout()
plt.savefig("charts/goals_distribution.png", dpi=300)
plt.close()

print("✓ Chart 5 Saved")

engine.dispose()

print("\nALL CHARTS GENERATED SUCCESSFULLY!")