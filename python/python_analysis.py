import pandas as pd
from sqlalchemy import create_engine

print("=" * 60)
print("FOOTBALL ANALYTICS - PYTHON EDA")
print("=" * 60)

engine = create_engine(
    "postgresql+psycopg2://postgres:GUNWANT45@localhost:5432/football_analytics"
)

match_df = pd.read_sql("SELECT * FROM match;", engine)
team_df = pd.read_sql("SELECT * FROM team;", engine)
league_df = pd.read_sql("SELECT * FROM league;", engine)

print("\nDataset Information")
print("-" * 40)

print("\nMatch Info")
print(match_df.info())

print("\nTeam Info")
print(team_df.info())

print("\nLeague Info")
print(league_df.info())

print("\n" + "=" * 60)

print("\nMissing Values")

print("\nMatch Table")
print(match_df.isnull().sum().sort_values(ascending=False).head(20))

print("\nTeam Table")
print(team_df.isnull().sum())

print("\nLeague Table")
print(league_df.isnull().sum())

print("\n" + "=" * 60)

print("\nNumerical Statistics")

print(match_df.describe())

engine.dispose()