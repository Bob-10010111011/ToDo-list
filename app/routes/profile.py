import os
from os import abort

from werkzeug.utils import secure_filename

from flask import Blueprint, render_template, request, redirect, url_for, current_app, flash
from flask_login import login_user, login_required, current_user, logout_user

from app import db
from app.models.task import Task
from app.models.user import User


profile_bp = Blueprint("profile", __name__)


@profile_bp.route('/profile')
@login_required
def profile():
    return redirect(url_for('todo.index'))



@profile_bp.route('/profile/update', methods=['POST'])
@login_required
def profile_update():
    first_name = request.form.get('first_name')
    last_name = request.form.get('last_name')

    if first_name:
        current_user.first_name = first_name

    if last_name:
        current_user.last_name = last_name

    avatar = request.files.get('avatar')
    if avatar:
        filename = secure_filename(avatar.filename)

        UPLOAD_FOLDER = os.path.join(current_app.root_path, 'static', 'uploads')
        path = os.path.join(UPLOAD_FOLDER, filename)

        avatar.save(path)
        current_user.avatar_path = f'/static/uploads/{filename}'


    db.session.commit()

    return redirect(url_for('todo.index'))



@profile_bp.route('/change_password', methods=["POST"])
@login_required
def change_password():
    user = current_user

    old_password = request.form.get('old_password')
    new_password = request.form.get('new_password')
    confirm_new = request.form.get('confirm_new')

    if not user.check_password(old_password):
        flash("Old password incorrect!")
        return redirect(url_for('todo.index'))

    if len(new_password) < 8:
        flash("Password must be at least 8 characters!")
        return redirect(url_for('todo.index'))

    if new_password != confirm_new:
        flash("Passwords do not match!")
        return redirect(url_for('todo.index'))

    if new_password == old_password:
        flash("Passwords are the same!")
        return redirect(url_for('todo.index'))

    user.set_password(new_password)
    db.session.commit()

    flash("Password changed successfully")

    logout_user()

    return redirect(url_for('auth.login'))



@profile_bp.route('/delete_profile', methods=["POST"])
@login_required
def delete_profile():
    user = current_user

    Task.query.filter_by(user_id=user.id).delete()

    db.session.delete(user)
    db.session.commit()

    logout_user()

    flash('Profile deleted')

    return redirect(url_for('auth.login'))