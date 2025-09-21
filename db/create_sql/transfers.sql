CREATE TABLE IF NOT EXISTS transfers (
    transfer_id INT PRIMARY KEY,
    player_name VARCHAR(100),
    first_name VARCHAR(50),
    last_name VARCHAR(50),
    date INT,
    old_team_id VARCHAR(10),
    new_team_id VARCHAR(10)
);
