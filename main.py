from src.load_to_db import execute_sql, insert_data

db_path = "db/volleyball.sqlite"
csv_file = "data/countries.csv"
tablename = "countries"

if __name__ == "__main__":
    # Example usage
    create_table_sql = """
    CREATE TABLE countries (
    country_code CHAR(2) PRIMARY KEY,
    country_name VARCHAR(100))
    """
    execute_sql(db_path=db_path, sql_command=create_table_sql)
    insert_data(filename=csv_file, tablename=tablename, db_path=db_path)
    print("")