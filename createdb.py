
import logging
from src.load_to_db import execute_sql, insert_data

DB_PATH = "db/volleyball.sqlite"

def create_tables_and_insert_data():
    table_list = [
        "awards","coaches", "countries", "matches", "players",
        "stadiums", "teams", "transfers"]
    
    for tablename in table_list:
        # load create SQL file
        create_table_sql = f"db/create_sql/{tablename}.sql"
        with open(create_table_sql, 'r') as file:
            sql_command = file.read()
        execute_sql(db_path=DB_PATH, sql_command=sql_command)
        csv_file = f"data/{tablename}.csv"
        insert_data(filename=csv_file, tablename=tablename, db_path=DB_PATH)


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO)
    create_tables_and_insert_data()
    logging.info("Database created and data inserted successfully.")
