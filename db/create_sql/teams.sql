CREATE TABLE IF NOT EXISTS teams (
    team_id VARCHAR(10) PRIMARY KEY,
    team_name VARCHAR(255),
    country_code VARCHAR(2),
    n_matches INT,
    n_tournaments INT,
    town VARCHAR(255),
    founded INTEGER, -- Use INTEGER to allow for numeric values
    FOREIGN KEY (country_code) REFERENCES countries(country_code)
);
