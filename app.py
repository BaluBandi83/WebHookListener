# app.py
import os
from flask import Flask, request, jsonify
from dotenv import load_dotenv
from db_utils import log_deleted_campaign
from email_utils import send_email_alert

load_dotenv()
app = Flask(__name__)
HOST = os.getenv("FLASK_HOST", "0.0.0.0")
PORT = int(os.getenv("FLASK_PORT", "5000"))

@app.route("/campaign_deleted", methods=["POST"])
def campaign_deleted():
    try:
        data = request.get_json(force=True)
    except Exception:
        return jsonify({"status":"error","message":"Invalid JSON"}), 400

    if not data or not data.get("campaign_id"):
        return jsonify({"status":"error","message":"campaign_id missing"}), 400

    # 1) Save to SQL Server
    try:
        log_deleted_campaign(data)
    except Exception as e:
        app.logger.error(f"DB insert failed: {e}")
        return jsonify({"status":"error","message":"DB error", "detail": str(e)}), 500

    # 2) Send email alert (do not break the webhook response if email fails)
    try:
        send_email_alert(data)
    except Exception as e:
        app.logger.error(f"Email failed: {e}")

    return jsonify({"status":"success","message":"Processed"}), 200

if __name__ == "__main__":
    app.run(host=HOST, port=PORT, debug=True)
