from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Hello! My Flask app is running successfully on Vercel."