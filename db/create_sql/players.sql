CREATE TABLE IF NOT EXISTS players (
    player_id VARCHAR(20) PRIMARY KEY,
    name VARCHAR(100),
    ranking INT,
    weight INT,
    position VARCHAR(30),
    height INT,
    country_code VARCHAR(2),  -- Foreign key to a countries table
    birthdate DATE,
    FOREIGN KEY (country_code) REFERENCES countries(country_code)
);
