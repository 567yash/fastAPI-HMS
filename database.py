import mysql.connector

def get_db():
    db = mysql.connector.connect(
        host = "localhost",
        user = "root",
        password = "Yash@2005",
        database = "HMS"
    )
    return db