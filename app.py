import random
import string

from flask import Flask, render_template,request,redirect

app = Flask(__name__)

links = {}

def make_code():
    characters = string.ascii_letters + string.digits
    code = ""
    for i in range(6):
        code = code + random.choice(characters)
        return code 

@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        long_url = request.form["long_url"]
        code = make_code()
        links[code] = long_url
        short_url = request.host_url + code
        return "Your short link is: " + short_url
    return render_template("index.html")

@app.route("/<code>")
def go(code):
    if code in links:
        return redirect(links[code])
    return "Sorry, that short link doesn't exist.", 404

if __name__ == "__main__":
    app.run(debug=True)