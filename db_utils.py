# db_utils.py
import os
import json
import pyodbc
from dotenv import load_dotenv

load_dotenv()

DRIVER = os.getenv("SQL_DRIVER")
SERVER = os.getenv("SQL_SERVER")
DATABASE = os.getenv("SQL_DATABASE")
AUTH_TYPE = os.getenv("SQL_AUTH_TYPE", "sql").lower()

def get_connection():
    if AUTH_TYPE == "windows":
        conn_str = f"DRIVER={{{DRIVER}}};SERVER={SERVER};DATABASE={DATABASE};Trusted_Connection=yes;"
    else:
        USER = os.getenv("SQL_USER")
        PWD = os.getenv("SQL_PASSWORD")
        conn_str = f"DRIVER={{{DRIVER}}};SERVER={SERVER};DATABASE={DATABASE};UID={USER};PWD={PWD}"
    return pyodbc.connect(conn_str, autocommit=False)

def log_deleted_campaign(payload: dict):
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """
        INSERT INTO dbo.DeletedCampaignLog (CampaignID, Payload)
        VALUES (?, ?)
        """,
        payload.get("campaign_id"),
        json.dumps(payload, ensure_ascii=False)
    )
    conn.commit()
    cursor.close()
    conn.close()
