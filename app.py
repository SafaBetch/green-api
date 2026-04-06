from flask import Flask, request, jsonify, send_from_directory
import requests
import os

app = Flask(__name__, static_folder='.')

def base_url(id_instance):
    return f"https://api.green-api.com/waInstance{id_instance}"

# Отдача статической HTML страницы
@app.route("/")
def index():
    return send_from_directory('.', 'index.html')

# Методы GREEN-API
@app.route("/getSettings", methods=["POST"])
def get_settings():
    data = request.json
    url = f"{base_url(data['idInstance'])}/getSettings/{data['apiToken']}"
    res = requests.get(url)
    return jsonify(res.json())

@app.route("/getStateInstance", methods=["POST"])
def get_state():
    data = request.json
    url = f"{base_url(data['idInstance'])}/getStateInstance/{data['apiToken']}"
    res = requests.get(url)
    return jsonify(res.json())

@app.route("/sendMessage", methods=["POST"])
def send_message():
    data = request.json
    url = f"{base_url(data['idInstance'])}/sendMessage/{data['apiToken']}"
    payload = {
        "chatId": data["phone"] + "@c.us",
        "message": data["message"]
    }
    res = requests.post(url, json=payload)
    return jsonify(res.json())

@app.route("/sendFileByUrl", methods=["POST"])
def send_file_by_url():
    data = request.json
    url = f"{base_url(data['idInstance'])}/sendFileByUrl/{data['apiToken']}"
    payload = {
        "chatId": data["phone"] + "@c.us",
        "urlFile": data["fileUrl"],
        "fileName": "file"
    }
    res = requests.post(url, json=payload)
    return jsonify(res.json())

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
