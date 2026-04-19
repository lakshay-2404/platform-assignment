from flask import Blueprint, request, jsonify
from models import db, Platform, Train

platform_blueprint = Blueprint("platform", __name__)

@platform_blueprint.route("/assign", methods=["POST"])
def assign_platform():
    data = request.json
    train_id = data["train_id"]
    train = Train.query.get(train_id)
    if not train:
        return jsonify({"message": "Train not found"}), 404

    available_platform = Platform.query.filter_by(status="Available").first()
    if not available_platform:
        return jsonify({"message": "No available platforms"}), 400

    available_platform.status = "Occupied"
    db.session.commit()

    return jsonify({"message": f"Platform {available_platform.platform_number} assigned to train {train.train_name}"})
