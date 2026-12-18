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
    data = request.get_json()
    user = User(username=data["username"], email=data["email"])
    db.session.add(user)
    db.session.commit()
    return jsonify(user_to_dict(user)), 201
