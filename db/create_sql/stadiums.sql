CREATE TABLE IF NOT EXISTS stadiums (
    stadium_id VARCHAR(20) PRIMARY KEY,
    stadium_name VARCHAR(255),
    country_code VARCHAR(2),
    town VARCHAR(255),
    opening_year INT,
    capacity INT,
    FOREIGN KEY (country_code) REFERENCES countries(country_code)
);
