-- Total Matches
SELECT COUNT(*) AS total_matches
FROM match;

-- Total Players
SELECT COUNT(*) AS total_players
FROM player;

-- Total Teams
SELECT COUNT(*) AS total_teams
FROM team;

-- Total Countries
SELECT COUNT(*) AS total_countries
FROM country;

-- Total Leagues
SELECT COUNT(*) AS total_leagues
FROM league;

-- Matches Played Per Country
SELECT
    c.name AS country,
    COUNT(m.id) AS total_matches
FROM match m
JOIN country c
ON m.country_id = c.id
GROUP BY c.name
ORDER BY total_matches DESC;

-- Teams Per Country
SELECT
    c.name,
    COUNT(DISTINCT t.team_api_id) AS teams
FROM team t
JOIN match m
ON t.team_api_id = m.home_team_api_id
JOIN country c
ON c.id = m.country_id
GROUP BY c.name
ORDER BY teams DESC;

-- ============================================
-- Top 10 Highest Scoring Teams
-- ============================================

SELECT
    t.team_long_name,
    SUM(
        CASE
            WHEN m.home_team_api_id = t.team_api_id
            THEN m.home_team_goal
            ELSE m.away_team_goal
        END
    ) AS total_goals
FROM team t
JOIN match m
ON t.team_api_id IN (m.home_team_api_id, m.away_team_api_id)
GROUP BY t.team_long_name
ORDER BY total_goals DESC
LIMIT 10;

-- ============================================
-- Top 10 Teams by Win Percentage
-- ============================================
SELECT
    t.team_long_name,

    COUNT(*) AS matches_played,

    SUM(
        CASE
            WHEN (m.home_team_api_id = t.team_api_id AND m.home_team_goal > m.away_team_goal)
              OR (m.away_team_api_id = t.team_api_id AND m.away_team_goal > m.home_team_goal)
            THEN 1
            ELSE 0
        END
    ) AS wins,

    ROUND(
        100.0 *
        SUM(
            CASE
                WHEN (m.home_team_api_id = t.team_api_id AND m.home_team_goal > m.away_team_goal)
                  OR (m.away_team_api_id = t.team_api_id AND m.away_team_goal > m.home_team_goal)
                THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS win_percentage

FROM team t

JOIN match m
ON t.team_api_id IN (m.home_team_api_id, m.away_team_api_id)

GROUP BY t.team_long_name

HAVING COUNT(*) > 100

ORDER BY win_percentage DESC

LIMIT 10;

-- ============================================
-- Teams that Conceded the Most Goals
-- ============================================

SELECT
    t.team_long_name,

    SUM(
        CASE
            WHEN m.home_team_api_id = t.team_api_id THEN m.away_team_goal
            ELSE m.home_team_goal
        END
    ) AS goals_conceded

FROM team t

JOIN match m
ON t.team_api_id IN (m.home_team_api_id, m.away_team_api_id)

GROUP BY t.team_long_name

ORDER BY goals_conceded DESC

LIMIT 10;

-- ============================================
-- Home Advantage by League
-- ============================================

SELECT
    l.name AS league,

    COUNT(*) AS total_matches,

    SUM(
        CASE
            WHEN m.home_team_goal > m.away_team_goal
            THEN 1
            ELSE 0
        END
    ) AS home_wins,

    ROUND(
        100.0 *
        SUM(
            CASE
                WHEN m.home_team_goal > m.away_team_goal
                THEN 1
                ELSE 0
            END
        ) / COUNT(*),
        2
    ) AS home_win_percentage

FROM match m

JOIN league l
ON m.league_id = l.id

GROUP BY l.name

ORDER BY home_win_percentage DESC;