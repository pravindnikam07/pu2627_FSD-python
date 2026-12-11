from flask import Flask, request, jsonify, render_template

# Create Flask application
app = Flask(__name__)

# In-memory list to store tasks
tasks = [
    {
        "id": 1,
        "title": "Calling students",
        "completed": False
    }
]

# Variable to generate unique task IDs
next_id = 2

# Home route
@app.route("/")
def home():
    return render_template("index.html")


# CREATE: Add a new task
@app.route("/tasks", methods=["POST"])
def create_task():

    global next_id

    # Receive JSON data
    data = request.get_json()

    # Check whether JSON data is provided
    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    # Get task title
    title = data.get("title")

    # Validate task title
    if not isinstance(title, str) or not title.strip():
        return jsonify({"error": "Task title is required"}), 400

    # Create a new task
    task = {
        "id": next_id,
        "title": title.strip(),
        "completed": False
    }

    # Add task to the list
    tasks.append(task)

    next_id += 1

    return jsonify(task), 201


# READ: Get all tasks
@app.route("/tasks", methods=["GET"])
def get_tasks():

    return jsonify(tasks), 200


# READ: Get a particular task by ID
@app.route("/tasks/<int:task_id>", methods=["GET"])
def get_task(task_id):

    for task in tasks:

        if task["id"] == task_id:
            return jsonify(task), 200

    return jsonify({"error": "Task not found"}), 404


# UPDATE: Update an existing task
@app.route("/tasks/<int:task_id>", methods=["PUT"])
def update_task(task_id):

    # Receive updated JSON data
    data = request.get_json()

    if not data:
        return jsonify({"error": "JSON data is required"}), 400

    # Search for the task
    for task in tasks:

        if task["id"] == task_id:

            # Update task title if provided
            if "title" in data:

                title = data["title"]

                if not isinstance(title, str) or not title.strip():
                    return jsonify({
                        "error": "Task title cannot be empty"
                    }), 400

                task["title"] = title.strip()

            # Update completion status if provided
            if "completed" in data:

                if not isinstance(data["completed"], bool):
                    return jsonify({
                        "error": "Completed must be true or false"
                    }), 400

                task["completed"] = data["completed"]

            return jsonify(task), 200

    return jsonify({"error": "Task not found"}), 404


# DELETE: Delete an existing task
@app.route("/tasks/<int:task_id>", methods=["DELETE"])
def delete_task(task_id):

    for task in tasks:

        if task["id"] == task_id:

            tasks.remove(task)

            return jsonify({
                "message": "Task deleted successfully"
            }), 200

    return jsonify({"error": "Task not found"}), 404


# Run Flask application
if __name__ == "__main__":

    app.run(debug=True)