from flask import Blueprint, render_template, request, redirect

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
def index():
    # Lazy import to avoid circular import
    from app import db
    from models.event import Event

    events = Event.query.all()
    return render_template("index.html", events=events)

@main_bp.route("/create", methods=["GET", "POST"])
def create_event():
    from app import db
    from models.event import Event

    if request.method == "POST":
        title = request.form["title"]
        description = request.form["description"]
        event = Event(title=title, description=description)
        db.session.add(event)
        db.session.commit()
        return redirect("/")
    return render_template("create_event.html")
