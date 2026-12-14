from flask import Flask, render_template
import requests


app = Flask(__name__)


@app.route("/")
def hjem():
    url = "https://bored-api.appbrewery.com/random"
    response = requests.get(url)
    data = response.json()
    return render_template(
        "index.html", fact=data["activity"], length=len(data["activity"])
    )


app.run(debug=True)
