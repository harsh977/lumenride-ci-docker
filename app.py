from flask import Flask

app = Flask(__name__)

@app.route("/")
def index():
    return "LumenRide Mobility Flask Service Running on Docker!"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=12056)
