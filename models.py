from database import db

class Train(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    train_name = db.Column(db.String(50), nullable=False)
    arrival_time = db.Column(db.String(10), nullable=False)
    departure_time = db.Column(db.String(10), nullable=False)
    status = db.Column(db.String(20), default="Scheduled")

class Platform(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    platform_number = db.Column(db.Integer, nullable=False, unique=True)
    status = db.Column(db.String(20), default="Available")

class Display(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    train_id = db.Column(db.Integer, db.ForeignKey("train.id"), nullable=False)
    platform_id = db.Column(db.Integer, db.ForeignKey("platform.id"), nullable=False)
    message = db.Column(db.String(100))
