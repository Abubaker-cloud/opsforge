from flask import Blueprint, request, jsonify, current_app

tasks_bp = Blueprint("tasks", __name__)

@tasks_bp.route("/health", methods=["GET"])
def health():
    return jsonify({
        "status": "healthy",
        "service": "opsforge-api"
    }), 200

@tasks_bp.route("/tasks", methods=["GET"])
def get_tasks():
    tasks = current_app.extensions["tasks"]

    return jsonify(tasks), 200

@tasks_bp.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):
    tasks = current_app.extensions["tasks"]

    task = next(
        (task for task in tasks if task["id"] == task_id),
        None
    )

    if task is None:
        return jsonify({"error": "Task not found"}), 404

    return jsonify(task), 200

@tasks_bp.route("/tasks", methods=["POST"])
def create_task():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400

    title = data.get("title")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "Valid title is required"}), 400

    tasks = current_app.extensions["tasks"]

    task = {
        "id": current_app.extensions["next_task_id"],
        "title": title.strip(),
        "completed": False
    }

    tasks.append(task)
    current_app.extensions["next_task_id"] += 1

    return jsonify(task), 201

@tasks_bp.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):
    tasks = current_app.extensions["tasks"]

    task = next(
        (task for task in tasks if task["id"] == task_id),
        None
    )

    if task is None:
        return jsonify({"error": "Task not found"}), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"error": "JSON object required"}), 400

    if "title" in data:
        if not isinstance(data["title"], str) or not data["title"].strip():
            return jsonify({"error": "Valid title is required"}), 400
        task["title"] = data["title"].strip()

    if "completed" in data:
        if not isinstance(data["completed"], bool):
            return jsonify({"error": "completed must be boolean"}), 400
        task["completed"] = data["completed"]

    return jsonify(task), 200

@tasks_bp.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):
    tasks = current_app.extensions["tasks"]

    task = next(
        (task for task in tasks if task["id"] == task_id),
        None
    )

    if task is None:
        return jsonify({"error": "Task not found"}), 404

    tasks.remove(task)

    return jsonify({"message": "Task deleted successfully"}), 200
