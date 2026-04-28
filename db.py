import mysql.connector
from dotenv import load_dotenv
import os

load_dotenv()

def get_connection():
    conn = mysql.connector.connect(
        host = os.getenv("DB_HOST"),
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD"),
        database = "USER_INFO"
    )
    return conn 

def initialize_db():
    conn = mysql.connector.connect(
        host = os.getenv("DB_HOST"),
        user = os.getenv("DB_USER"),
        password = os.getenv("DB_PASSWORD")
    )
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS USER_INFO")
    cursor.execute("USE USER_INFO")
    cursor.execute("""CREATE TABLE INFORMATION(
                    user_id INT AUTO_INCREMENT PRIMARY KEY,
        username VARCHAR(255),
        password VARCHAR(60),
        balance FLOAT,
        initial_balance FLOAT)"""
                   )
    
    cursor.execute("""CREATE TABLE transactions (
    account_id  INT NOT NULL,
    type        VARCHAR(20),  
    amount      DECIMAL(10,2),
    description VARCHAR(255),
    created_at  TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (account_id) REFERENCES INFORMATION (user_id)
)  """)


    cursor.close()
    conn.close()

    

