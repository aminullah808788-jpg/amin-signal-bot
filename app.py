import os
import requests
from flask import Flask, jsonify, request, send_from_directory

app = Flask(__name__, static_folder="static")
API_BASE = "https://api.quantexbot.pro/v1"
API_KEY = os.environ.get("QUANTEX_API_KEY", "").strip()
ALLOWED_PAIRS = {"EURUSD_otc", "GBPUSD_otc", "USDJPY_otc"}
ALLOWED_TF = {"M1", "M5"}

def api_headers():
    return {"Authorization": f"Bearer {API_KEY}", "Content-Type": "application/json"}

@app.get("/")
def home():
    return send_from_directory("static", "index.html")

@app.get("/api/health")
def health():
    return jsonify({
        "ok": True,
        "api_key_configured": bool(API_KEY),
        "provider": "QUANTEX",
        "note": "A configured key is not proof of successful API access; generate a test signal to verify."
    })

@app.post("/api/signal")
def create_signal():
    if not API_KEY:
        return jsonify({"ok": False, "error": "Server API key is not configured. Add QUANTEX_API_KEY in your hosting Environment settings."}), 503

    body = request.get_json(silent=True) or {}
    pair = body.get("pair", "EURUSD_otc")
    timeframe = body.get("timeframe", "M1")
    strategy = body.get("strategy", "hybrid")

    if pair not in ALLOWED_PAIRS:
        return jsonify({"ok": False, "error": "Unsupported pair."}), 400
    if timeframe not in ALLOWED_TF:
        return jsonify({"ok": False, "error": "Unsupported timeframe."}), 400

    payload = {
        "broker": "quotex",
        "mode": "manual",
        "pair": pair,
        "timeframe": timeframe,
        "strategy": strategy,
        "mtg": 0
    }

    try:
        response = requests.post(
            f"{API_BASE}/signals",
            headers=api_headers(),
            json=payload,
            timeout=35
        )
        try:
            data = response.json()
        except ValueError:
            data = {"message": response.text[:500]}

        if not response.ok:
            return jsonify({
                "ok": False,
                "provider_status": response.status_code,
                "error": data.get("error") or data.get("message") or "QUANTEX API request failed.",
                "provider_response": data
            }), response.status_code

        signal = (data.get("data") or {})
        direction = signal.get("direction")
        if direction == "CALL":
            signal["display_direction"] = "UP"
        elif direction == "PUT":
            signal["display_direction"] = "DOWN"
        else:
            signal["display_direction"] = "WAIT"

        return jsonify({"ok": True, "signal": signal, "provider": "QUANTEX"})
    except requests.RequestException as exc:
        return jsonify({"ok": False, "error": f"Could not reach QUANTEX API: {str(exc)}"}), 502

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=int(os.environ.get("PORT", "5000")))
