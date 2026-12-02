from flask import Flask, render_template

app = Flask(__name__)

@app.route("/")
def SayHello():
    return render_template("index.html")

@app.route("/feed", methods=["POST"])
def GiveFood():
    return "Food given"

app.run()