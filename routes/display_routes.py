from flask import Blueprint, jsonify
from models import db, Train, Platform, Display

display_blueprint = Blueprint("display", __name__)

@display_blueprint.route("/", methods=["GET"])
def get_displays():
    displays = Display.query.all()
    return jsonify([{
        "train_id": d.train_id,
        "platform_id": d.platform_id,
        "message": d.message
    } for d in displays])
