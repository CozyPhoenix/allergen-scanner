from flask import Flask, render_template, request, jsonify
import json
import os

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PATH = os.path.join(BASE_DIR, "products.json")

with open(DATA_PATH) as f:
    PRODUCTS = json.load(f)

@app.route("/")
def index():
    return render_template("index.html")

@app.route("/search")
def search():
    query = request.args.get("q", "").strip().lower()

    if not query:
        return render_template("results.html", results=[], query=query)

    matches = [p for p in PRODUCTS if query in p.get("name", "").lower()]

    if not matches:
        matches = [
            p for p in PRODUCTS
            if str(p.get("barcode", "")).strip() == query
        ]

    return render_template("results.html", results=matches, query=query)

@app.route("/scan")
def scan():
    return render_template("scan.html")

@app.route("/api/products")
def api():
    return jsonify(PRODUCTS)

@app.route("/health")
def health():
    return {"status": "ok", "products_loaded": len(PRODUCTS)}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
