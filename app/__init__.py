from flask import Flask

def create_app():
    app = Flask(__name__)

    app.config["TESTING"] = False

    app.extensions["tasks"] = []
    app.extensions["next_task_id"] = 1

    from app.routes.tasks import tasks_bp

    app.register_blueprint(tasks_bp)

    return app
