from flask import Blueprint, render_template, request, redirect, url_for, flash
from flask_login import login_user, login_required, logout_user, current_user
from app import db
from app.models.user import User
import re
from app.models.task import Task


auth = Blueprint("auth", __name__)

@auth.route('/login', methods=["GET", "POST"])
def login():
    if request.method == 'GET':
        return render_template('login.html')


    identifier = request.form.get('identifier')
    password = request.form.get('password')


    existing = User.query.filter(
        (User.username == identifier) | (User.email == identifier)
    ).first()

    if not existing:
        flash("User doesn't exist")
        return render_template("login.html", identifier=identifier, password=password)


    if not existing.check_password(password):
        flash("Wrong password")
        return render_template("login.html", identifier=identifier, password=password)


    login_user(existing)
    return redirect(url_for('todo.index'))



@auth.route('/register', methods=["GET", "POST"])
def register():
    if request.method == 'GET':
        return render_template('register.html')

    # POST
    identifier = request.form.get('identifier')
    username = request.form.get('username')
    password = request.form.get('password')
    confirm = request.form.get('confirm_password')

    email_regex = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    phone_regex = r'^\+?\d{10,15}$'

    # invalid identifier
    if not (re.match(email_regex, identifier) or re.match(phone_regex, identifier)):
        flash("Invalid format")
        return render_template(
            "register.html",
            identifier=identifier,
            username=username,
            password=password,
            confirm=confirm
        )

    # password too short
    if len(password) < 8:
        flash("Password must be at least 8 characters")
        return render_template(
            "register.html",
            identifier=identifier,
            username=username,
            password=password,
            confirm=confirm
        )

    # user exists
    existing = User.query.filter(
        (User.username == username) | (User.email == identifier)
    ).first()

    if existing:
        flash("User already exists")
        return render_template(
            "register.html",
            identifier=identifier,
            username=username,
            password=password,
            confirm=confirm
        )

    # passwords mismatch
    if password != confirm:
        flash("Passwords do not match")
        return render_template(
            "register.html",
            identifier=identifier,
            username=username,
            password=password,
            confirm=confirm
        )

    # create user
    user = User(username=username, email=identifier)
    user.set_password(password)

    db.session.add(user)
    db.session.commit()

    login_user(user)
    return redirect(url_for('todo.index'))




@auth.route('/logout')
@login_required
def logout():
    logout_user()
    return redirect(url_for('auth.login'))


