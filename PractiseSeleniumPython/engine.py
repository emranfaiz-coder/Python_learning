from sqlalchemy import create_engine
import pandas as pd

def get_engine():
    server = "DESKTOP-ELIUJ2D"   # or just MACHINENAME
    database = "TRAINING"

    connection_url = (
        "mssql+pyodbc://@"
        f"{server}/{database}"
        "?driver=ODBC+Driver+17+for+SQL+Server"
        "&trusted_connection=yes"
    )

    engine = create_engine(
        connection_url,
        pool_pre_ping=True,   # avoids stale connections
        pool_size=5,
        max_overflow=10
    )
    return engine

