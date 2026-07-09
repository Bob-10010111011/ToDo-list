from os import abort

from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user
from app import db
from app.models.task import Task



todo_bp = Blueprint("todo", __name__)



@todo_bp.route('/') # main page
@login_required
def index():
    user_id = current_user.id
    c_u_all_tasks = Task.query.filter(Task.user_id == user_id)
    filter = request.args.get("filter")


    all_tasks = c_u_all_tasks.all()
    total = len(all_tasks)
    done = len([t for t in all_tasks if t.done])
    active = total - done



    tasks = c_u_all_tasks
    if filter == "Active":
        tasks = c_u_all_tasks.filter(Task.done == False)
    elif filter == "Done":
        tasks = c_u_all_tasks.filter(Task.done == True)

    tasks = tasks.order_by(Task.done.asc(), Task.id.desc()).all()


    return render_template('index.html', tasks=tasks, total=total, done=done, active=active, user=current_user)



@todo_bp.route('/add', methods=['POST']) # adding task
@login_required
def add_task():
    text = request.form.get('task')
    done = bool(request.form.get('done'))
    user_id = current_user.id
    task = Task(text=text, done=done, user_id=user_id)


    db.session.add(task)
    db.session.commit()

    return redirect(url_for('todo.index'))



@todo_bp.route('/toggle_task/<id>')
@login_required
def toggle_task(id):
    user_id = current_user.id
    task = Task.query.filter_by(id=id, user_id=user_id).first()


    if task:
        task.done = not task.done

        db.session.commit()

    return redirect(url_for('todo.index'))



@todo_bp.route('/delete_task/<id>', methods=['POST'])
@login_required
def delete_task(id):
    user_id = current_user.id
    current_filter = request.form.get('filter')
    task = Task.query.filter_by(id=id, user_id=user_id).first()

    if task:

        db.session.delete(task)
        db.session.commit()

    return redirect(url_for('todo.index', filter=current_filter))



@todo_bp.route('/edit/<int:id>', methods=['POST'])
@login_required
def edit_task(id):
    new_text = request.form.get('text')

    task = Task.query.get_or_404(id)

    if task.user_id != current_user.id:
        abort(403)

    task.text = new_text
    db.session.commit()

    return redirect(url_for('todo.index'))









