from flask import Blueprint, request, jsonify
from models import db, Train

train_blueprint = Blueprint("train", __name__)

@train_blueprint.route("/", methods=["POST"])
def add_train():
    data = request.json
    new_train = Train(
        train_name=data["train_name"],
        arrival_time=data["arrival_time"],
        departure_time=data["departure_time"]
    )
    db.session.add(new_train)
    db.session.commit()
    return jsonify({"message": "Train added successfully", "train_id": new_train.id}), 201

@train_blueprint.route("/", methods=["GET"])
def get_trains():
    trains = Train.query.all()
    return jsonify([{"id": t.id, "name": t.train_name, "status": t.status} for t in trains])
