from flask import Flask, request, jsonify
from flask_cors import CORS
import requests
import json

app = Flask(__name__)
CORS(app)

SERPER_API_KEY = "5769dc57d9753a1fbdc20c227b3d758209bacec6"

def search_google_serper(query):
    url = "https://google.serper.dev/search"
    payload = {"q": query}
    headers = {
        "X-API-KEY": SERPER_API_KEY,
        "Content-Type": "application/json"
    }
    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        data = response.json()

        results = []
        if "organic" in data:
            for item in data["organic"][:5]:  # 5 نتیجه برتر
                results.append({
                    "title": item.get("title", ""),
                    "snippet": item.get("snippet", ""),
                    "url": item.get("link", "")
                })
        return results
    except Exception as e:
        return [{"title": "Error", "snippet": str(e), "url": ""}]

def summarize_results(results, max_words=50):
    summary = ""
    for item in results:
        snippet = item.get("snippet", "")
        summary += snippet + " "
    words = summary.split()
    if len(words) > max_words:
        summary = " ".join(words[:max_words]) + "..."
    return summary

@app.route("/command", methods=["POST"])
def command():
    data = request.json
    action = data.get("action", "").lower()
    param = data.get("param", "")
    if action == "search":
        results = search_google_serper(param)
        summary = summarize_results(results, max_words=50)
        return jsonify({"summary": summary, "results": results})
    return jsonify({"error": "Unknown action"}), 400

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
