# quick_check.py
from db_utils import get_connection

def fetch_last(n=10):
    conn = get_connection()
    cur = conn.cursor()
    cur.execute("SELECT TOP (?) LogID, CampaignID, LoggedAt, Payload FROM dbo.DeletedCampaignLog ORDER BY LoggedAt DESC", (n,))
    rows = cur.fetchall()
    cur.close()
    conn.close()
    return rows

if __name__ == "__main__":
    for r in fetch_last(10):
        print(r)
