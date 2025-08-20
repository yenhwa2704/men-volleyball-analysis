CREATE TABLE IF NOT EXISTS matches (
    match_id INTEGER PRIMARY KEY,
    name TEXT,
    date DATE,
    league TEXT,
    n_set_team1 INTEGER,
    n_set_team2 INTEGER,
    first_team_id TEXT,
    second_team_id TEXT
);
