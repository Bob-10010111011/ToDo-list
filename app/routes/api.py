from app import db
from flask import Blueprint, request, jsonify
from flask_login import login_required, current_user
from app.models.task import Task

api_bp = Blueprint("api", __name__)


@api_bp.route("/api/tasks", methods=["GET"])
@login_required
def get_tasks():
    user_id = current_user.id
    all_tasks = Task.query.filter(Task.user_id == user_id).all()
    response = [t.to_dict() for t in all_tasks]
    return response


@api_bp.route("/api/tasks", methods=["POST"])
@login_required
def create_task():
    if not request.is_json:
        return jsonify({"error": "Unsupported Content Type"}), 415

    data = request.get_json(silent=True)
    if not isinstance(data, dict):
        return jsonify({"error": "Body must be a JSON object"}), 400
    text = data.get("text", "")

    if not isinstance(text, str):
        return jsonify({"error": "Incorrect type"}), 400
    if not text.strip():
        return jsonify({"error": "Text is required"}), 400

    user_id = current_user.id
    task = Task(text=text, user_id=user_id)

    db.session.add(task)
    db.session.commit()

    return jsonify(task.to_dict()), 201


@api_bp.route("/api/tasks/<int:task_id>", methods=["DELETE"])
@login_required
def delete_task(task_id):
    user_id = current_user.id
    task = Task.query.filter_by(id=task_id, user_id=user_id).first()

    if task is None:
        return jsonify({"error": "Not Found"}), 404

    db.session.delete(task)
    db.session.commit()

    return jsonify({"info": "task has been deleted"}), 200