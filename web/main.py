import os
from flask import Flask, redirect, render_template, request, session
from data import Data
from search import Search


app = Flask(__name__)
app.secret_key = os.getenv("FLASK_SECRET_KEY", "change-this-development-secret")

app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE="Lax",
)


@app.before_request
def record_visitor():.
    if request.endpoint == "static":
        return

    if not session.get("visitor_recorded"):
        try:
            Data(request).save_visitor()
            session["visitor_recorded"] = True
        except Exception as error:
            # A database outage should not make the website unavailable.
            app.logger.exception("Could not save website visitor: %s", error)


@app.route("/", methods=["GET", "POST"])
def home():
    if request.method == "POST":
        search_term = request.form["search"]

        find = Search()
        sub_1, sub_2 = 1000, 3000
        channel_data = find.Youtube(search_term, sub_1, sub_2, 2)

        if channel_data is None:
            return redirect("/email")

        return render_template(
            "results.html",
            videos=channel_data,
            keyword=search_term,
        )

    return render_template("home.html")


@app.route("/email", methods=["GET", "POST"])
def error():
    if request.method == "POST":
        # The submitted email is not stored in the database.
        return render_template("red.html")

    return render_template("error_traffic.html")


@app.route("/about")
def about():
    return render_template("about.html")


@app.route("/benefits")
def benefits():
    return render_template("benefits.html")


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=1900)