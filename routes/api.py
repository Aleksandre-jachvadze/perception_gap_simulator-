from flask import Blueprint, jsonify, request
from app import db
from models.event import Event
from models.role import Role
from models.perception import Perception
from core.engine import analyze_event

api_bp = Blueprint("api", __name__, url_prefix="/api")

# ===== GET all events =====
@api_bp.route("/events", methods=["GET"])
def get_events():
    events = Event.query.all()
    return jsonify([{"id": e.id, "title": e.title, "description": e.description} for e in events])

# ===== GET single event + analysis =====
@api_bp.route("/events/<int:event_id>", methods=["GET"])
def get_event(event_id):
    event = Event.query.get_or_404(event_id)
    perceptions = Perception.query.filter_by(event_id=event.id).all()
    analysis = analyze_event(perceptions)
    return jsonify({
        "id": event.id,
        "title": event.title,
        "description": event.description,
        "analysis": analysis
    })

# ===== POST new event =====
@api_bp.route("/events", methods=["POST"])
def create_event_api():
    data = request.json
    if not data or "title" not in data:
        return jsonify({"error": "Title required"}), 400

    event = Event(title=data["title"], description=data.get("description", ""))
    db.session.add(event)
    db.session.commit()
    return jsonify({"id": event.id, "title": event.title, "description": event.description}), 201

# ===== POST perception =====
@api_bp.route("/events/<int:event_id>/perceptions", methods=["POST"])
def add_perception_api(event_id):
    data = request.json
    if not data or "role_id" not in data or "score" not in data:
        return jsonify({"error": "role_id and score required"}), 400

    perception = Perception(event_id=event_id, role_id=data["role_id"], score=data["score"])
    db.session.add(perception)
    db.session.commit()
    return jsonify({"id": perception.id, "role_id": perception.role_id, "score": perception.score}), 201

# ===== GET all roles =====
@api_bp.route("/roles", methods=["GET"])
def get_roles():
    roles = Role.query.all()
    return jsonify([{"id": r.id, "name": r.name} for r in roles])
from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from config import Config

db = SQLAlchemy()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)
    db.init_app(app)

    # ===== import Blueprints =====
    from routes.main import main_bp
    from routes.api import api_bp

    # ===== register Blueprints =====
    app.register_blueprint(main_bp)
    app.register_blueprint(api_bp)

    with app.app_context():
        db.create_all()
    
    return app

app = create_app()

if __name__ == "__main__":
    app.run(debug=True)
