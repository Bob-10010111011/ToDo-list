from flask import Blueprint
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
