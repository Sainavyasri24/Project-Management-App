from flask import Flask, render_template
from flask_login import LoginManager
from database import db
from models import User
from routes.auth_routes import auth_bp
from routes.task_routes import task_bp
from routes.report_routes import report_bp

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Database setup
app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///project_management.db"
db.init_app(app)

# Login manager
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = "auth.login"

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(task_bp)
app.register_blueprint(report_bp)

@app.route('/')
def home():
    return render_template('dashboard.html')

if __name__ == "__main__":
    with app.app_context():
        db.create_all()
    app.run(debug=True)
