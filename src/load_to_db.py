import pandas as pd
import sqlite3
from src.utils import error_handler


@error_handler
def execute_sql(db_path: str, sql_command: str) -> None:
    """
    Execute a SQL command on the SQLite database specified by db_path.

    Args:
        db_path (str): Path to the SQLite database file.
        sql_command (str): SQL command to execute.
    """
    conn = sqlite3.connect(db_path)
    cursor = conn.cursor()
    cursor.execute(sql_command)
    conn.commit()
    cursor.close()
    conn.close()


@error_handler
def insert_data(filename: str, tablename: str, db_path: str, if_exists: str = 'replace') -> None:
    """
    Load a CSV file and insert its data into a SQLite table.

    Args:
        filename (str): Path to the CSV file.
        tablename (str): Name of the target table in the database.
        dbconn (sqlite3.Connection): SQLite connection object.
        insert_type (str): 'append' to add to existing data, 'truncate' to overwrite. Default is 'truncate'.
    """
    dbconn = sqlite3.connect(db_path)
    df = pd.read_csv(filename)
    df.to_sql(tablename, dbconn, if_exists=if_exists, index=False)
    dbconn.close()
