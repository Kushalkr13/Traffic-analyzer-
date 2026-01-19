from flask import Flask, render_template
import os

app = Flask(__name__)

TOMTOM_API_KEY = "a4ITR03EECFWDc7ewmPwEnsSIYokdWYl"  # API key

@app.route("/")
def home():
    return render_template("map.html", api_key=TOMTOM_API_KEY)

if __name__ == "__main__":
    app.run(debug=True)
