import mysql.connector

def connect() -> connection:
    connection = mysql.connector.connect(
        host="-",
        user="-",
        password="-",
        database="-",
        port=-1
    )

    return connection