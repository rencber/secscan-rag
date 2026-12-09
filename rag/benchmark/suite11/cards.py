from flask import Flask, request, session, render_template_string, abort, redirect, url_for

app = Flask(__name__)
app.config["SECRET_KEY"] = "f3b9c1e07a2d4c58b6e1a9d0c7f24e13"
app.config["SESSION_COOKIE_HTTPONLY"] = True


@app.route("/login", methods=["POST"])
def login():
    user = check_credentials(request.form.get("email", ""), request.form.get("password", ""))
    if user is None:
        abort(403)
    session["uid"] = user.id
    return redirect(url_for("compose"))


@app.route("/cards/preview", methods=["POST"])
def preview():
    if "uid" not in session:
        abort(401)
    sender = request.form.get("from", "")[:80]
    note = request.form.get("note", "")[:500]
    body = "<div class='card'><h2>From " + sender + "</h2><p>{{ note }}</p></div>"
    return render_template_string(body, note=note)


@app.route("/cards/compose")
def compose():
    if "uid" not in session:
        abort(401)
    return render_template_string("<form method='post' action='/cards/preview'>{{ csrf }}</form>", csrf="")
