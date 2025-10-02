from flask import Flask, render_template

app = Flask(__name__)

# Home page
@app.route("/")
def home():
    return render_template("index.html", title="Home")

# About page
@app.route("/about")
def about():
    return render_template("about.html", title="About")

# Projects page
@app.route("/projects")
def projects():
    return render_template("projects.html", title="Projects")

if __name__ == "__main__":
    app.run(debug=True)
