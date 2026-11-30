from flask import Flask

app = Flask(__name__)

@app.route("/")
def SayHello():
    return "Hello"

app.run()