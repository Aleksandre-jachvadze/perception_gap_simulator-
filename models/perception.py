from app import db

class Perception(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    score = db.Column(db.Integer)

    event_id = db.Column(db.Integer, db.ForeignKey("event.id"))
    role_id = db.Column(db.Integer, db.ForeignKey("role.id"))

    event = db.relationship("Event")
    role = db.relationship("Role")
