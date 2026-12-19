from flask import Blueprint, jsonify, request
from app.database import db
from app.models import Task, User

tasks_bp = Blueprint("tasks", __name__)


def task_to_dict(task):
    return {
        "id": task.id,
        "title": task.title,
        "description": task.description,
        "done": task.done,
        "created_at": task.created_at.isoformat(),
        "user_id": task.user_id,
    }


@tasks_bp.route("/tasks", methods=["GET"])
def get_tasks():
    tasks = Task.query.all()
    result = []
    for task in tasks:
        result.append(task_to_dict(task))
    return jsonify(result)


@tasks_bp.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    task = Task.query.get_or_404(task_id)
    return jsonify(task_to_dict(task))


@tasks_bp.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json(silent=True)
    if not data or not data.get("title"):
        return jsonify({"error": "title is required"}), 400

    user_id = data.get("user_id")
    if user_id is not None and db.session.get(User, user_id) is None:
        return jsonify({"error": "user does not exist"}), 400

    task = Task(
        title=data["title"],
        description=data.get("description"),
        user_id=user_id,
    )
    db.session.add(task)
    db.session.commit()
    return jsonify(task_to_dict(task)), 201


@tasks_bp.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    task = Task.query.get_or_404(task_id)
    data = request.get_json(silent=True)
    if not data:
        return jsonify({"error": "request body must be JSON"}), 400
    if "title" in data and not data["title"]:
        return jsonify({"error": "title cannot be empty"}), 400

    task.title = data.get("title", task.title)
    task.description = data.get("description", task.description)
    task.done = data.get("done", task.done)
    db.session.commit()
    return jsonify(task_to_dict(task))


@tasks_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    task = Task.query.get_or_404(task_id)
    db.session.delete(task)
    db.session.commit()
    return jsonify({"message": "task deleted"})
