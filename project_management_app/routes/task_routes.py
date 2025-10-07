from flask import Blueprint, render_template, request, redirect, url_for
from flask_login import login_required, current_user
from database import db
from models import Task, Project
from datetime import datetime

task_bp = Blueprint('task', __name__, url_prefix='/tasks')

@task_bp.route('/dashboard')
@login_required
def dashboard():
    projects = Project.query.all()
    tasks = Task.query.all()
    return render_template('dashboard.html', projects=projects, tasks=tasks)

@task_bp.route('/add', methods=['POST'])
@login_required
def add_task():
    title = request.form['title']
    project_id = request.form['project_id']
    deadline = datetime.strptime(request.form['deadline'], "%Y-%m-%d")
    new_task = Task(title=title, project_id=project_id, assigned_to=current_user.id, deadline=deadline)
    db.session.add(new_task)
    db.session.commit()
    return redirect(url_for('task.dashboard'))
