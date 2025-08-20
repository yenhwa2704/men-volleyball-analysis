CREATE TABLE IF NOT EXISTS awards (
    award_id INT PRIMARY KEY,
    player_id VARCHAR(20) NOT NULL,
    award_name VARCHAR(100) NOT NULL,
    league VARCHAR(100) NOT NULL,
    award_date YEAR NOT NULL,
    FOREIGN KEY (player_id) REFERENCES players(player_id)
);
