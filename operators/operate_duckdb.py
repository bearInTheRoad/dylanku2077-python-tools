import duckdb
import pandas as pd

def reg_dataframe_to_duckdb(df, table_name='my_table', con=None):
    """
    Register a pandas DataFrame into DuckDB.
    Note that this is not store it into duckdb. It only enpowers you to use the DataFrame as a duckdb table.
    
    Args:
        df: pandas DataFrame to read
        table_name: name for the table in DuckDB
        con: existing DuckDB connection (creates new one if None)
    
    Returns:
        DuckDB connection object
    """
    if con is None:
        con = duckdb.connect(':memory:')
    
    # Register the DataFrame as a DuckDB table
    con.register(table_name, df)
    
    return con

def load_dataframe_to_duckdb(df, table_name='my_table', con=None, if_exists='replace'):
    """
    Actually insert DataFrame data into a DuckDB table.
    
    Args:
        df: pandas DataFrame to load
        table_name: name for the persistent table
        con: DuckDB connection (creates new one if None)
        if_exists: 'replace', 'append', or 'fail'
    
    Returns:
        DuckDB connection object
    """
    if con is None:
        con = duckdb.connect('my_database.db')  # or ':memory:' for in-memory
    
    # Create table and insert data
    if if_exists == 'replace':
        con.execute(f"DROP TABLE IF EXISTS {table_name}")
    
    elif if_exists == 'append':
        con.execute(f"INSERT INTO {table_name} SELECT * FROM df")
        return con

    con.execute(f"CREATE TABLE {table_name} AS SELECT * FROM df")
    
    return con
