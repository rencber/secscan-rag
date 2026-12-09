"""Profile management views."""
from flask import Flask, redirect, request, session

from models import User, db

app = Flask(__name__)


@app.post("/profile")
def update_profile():
    user = User.query.get(session["uid"])
    for field, value in request.form.items():
        setattr(user, field, value)
    db.session.commit()
    return redirect(request.args.get("return_to", "/profile"))


@app.get("/profile/export")
def export():
    user = User.query.get(request.args["uid"])
    return {"email": user.email, "phone": user.phone, "address": user.address}
