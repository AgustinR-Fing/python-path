from flask import Blueprint, jsonify, request
from app.database import db
from app.models import User

users_bp = Blueprint("users", __name__)


def user_to_dict(user):
    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "created_at": user.created_at.isoformat(),
    }


@users_bp.route("/users", methods=["GET"])
def get_users():
    users = User.query.all()
    result = []
    for user in users:
        result.append(user_to_dict(user))
    return jsonify(result)


@users_bp.route("/users", methods=["POST"])
def create_user():
    data = request.get_json(silent=True)
    if not data or not data.get("username") or not data.get("email"):
        return jsonify({"error": "username and email are required"}), 400

    if User.query.filter_by(username=data["username"]).first():
        return jsonify({"error": "username already exists"}), 409
    if User.query.filter_by(email=data["email"]).first():
        return jsonify({"error": "email already exists"}), 409

    user = User(username=data["username"], email=data["email"])
    db.session.add(user)
    db.session.commit()
    return jsonify(user_to_dict(user)), 201
