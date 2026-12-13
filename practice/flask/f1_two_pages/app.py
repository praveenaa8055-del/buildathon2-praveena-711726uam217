from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Home</h1><p>Welcome!</p><a href='/about'>About me</a>"


@app.route("/about")
def about():
    return "<h1>About</h1><p>I am learning Flask.</p><a href='/'>Home</a>"


if __name__ == "__main__":
    app.run(debug=True, port=8000)

