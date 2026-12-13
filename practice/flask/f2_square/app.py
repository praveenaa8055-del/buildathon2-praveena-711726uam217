
from flask import Flask

app = Flask(__name__)


@app.route("/")
def home():
    return "<h1>Home</h1><a href='/square/7'>Square of 7</a>"


# TODO 1: add a route for URLs like /square/7
#   Hint: a route with a variable part looks like @app.route("/hello/<name>").
#         Use <int:n> instead of <name>: the int: turns the URL text into a number.

# TODO 2: right below the route, write the function: def square(n):
#   Hint: return an f-string, for example f"<h1>{n} × {n} = ...</h1>"
#         Python multiplies with *
@app.route("/square/<int:n>")
def square(n):
    return {n * n}
# TODO 3: add a link back to the home page in the square page.
#   Hint: <a href='/'>Home</a>

# TODO 4 (extra): add /cube/<int:n> that shows n × n × n.
#   Then try /square/hello in the browser. What happens, and why?


if __name__ == "__main__":
    app.run(debug=True, port=8000)
