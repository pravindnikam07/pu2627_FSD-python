## **Objective(s):**
1. To understand the fundamentals of the Flask web framework.
2. To create a basic web application using Flask.
3. To understand RESTful API endpoints and HTTP methods.
4. To implement Create, Read, Update, and Delete (CRUD) operations.
5. To store and manage task data using an in-memory Python list.
6. To test Flask API endpoints using an API testing tool or browser.

## **Outcome**
After completing this practical, students will be able to:
1. Install and configure the Flask framework.
2. Develop a basic Flask application.
3. Create API endpoints using different HTTP methods.
4. Perform CRUD operations on task records.
5. Send and receive JSON data through REST API endpoints.
6. Understand how an API manages data stored in an in-memory list.

## **Problem Statement:**
Develop a Flask app with endpoints to create, read, update, and delete CRUD tasks in an in-memory list.

## **Background Study:**

### 1. Introduction to Flask

Flask is a lightweight Python web framework used to develop web applications and REST APIs.

A web framework provides reusable tools and functions that make application development easier.

Flask helps developers:
- Create web applications using Python.
- Define URL routes.
- Handle HTTP requests and responses.
- Receive and return JSON data.
- Develop RESTful APIs.

Flask is called a micro-framework because it provides the essential features required to build web applications without forcing developers to use a particular project structure or database.

### 2. Installing Flask

Flask is an external Python package. It must be installed before it can be used.

**Installation command:**

```bash
pip install flask
```

To verify the installation:

```bash
pip show flask
```

To check the installed Flask version:

```bash
python -m flask --version
```

### 3. Creating a Flask Application

The `Flask` class is used to create a Flask application.

Example:

```python
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Flask!"

if __name__ == "__main__":
    app.run(debug=True)
```

**Explanation:**

- `from flask import Flask` imports the Flask class.
- `app = Flask(__name__)` creates a Flask application object.
- `@app.route("/")` defines the URL route for the home page.
- `home()` is the function executed when the home route is accessed.
- `app.run(debug=True)` starts the Flask development server with debug mode enabled.

### 4. What is an API?

API stands for Application Programming Interface.

An API allows two software applications to communicate with each other.

For example, a frontend application can communicate with a Flask backend through API endpoints to create, retrieve, update, or delete tasks.

An API endpoint is a specific URL through which an application provides a particular operation.

Example:

```text
http://127.0.0.1:5000/tasks
```

### 5. HTTP Methods

HTTP methods define the type of operation a client wants to perform on a server resource.

The following HTTP methods are used in CRUD operations:

| HTTP Method | CRUD Operation | Purpose |
|---|---|---|
| POST | Create | Creates a new task |
| GET | Read | Retrieves task information |
| PUT | Update | Updates an existing task |
| DELETE | Delete | Deletes an existing task |

### 6. Understanding CRUD Operations

CRUD represents four basic operations used to manage data.

**Create**

Adds a new task to the application.

Example task:

```json
{
    "id": 1,
    "title": "Complete Python Practical",
    "completed": false
}
```

**Read**

Retrieves all tasks or a particular task using its ID.

**Update**

Changes the information of an existing task.

For example, the task title can be changed or its completion status can be updated.

**Delete**

Removes a task from the application using its ID.

### 7. In-Memory List in Python

An in-memory list is a Python list used to store data while the program is running.

Example:

```python
tasks = [
    {"id": 1, "title": "Learn Python", "completed": False},
    {"id": 2, "title": "Learn Flask", "completed": True}
]
```

In this example:
- `tasks` is a Python list.
- Each task is represented as a dictionary.
- Each dictionary contains an ID, title, and completion status.

Common list operations:

| Operation | Python Syntax | Purpose |
|---|---|---|
| Add | `tasks.append(task)` | Adds a new task |
| Read | `print(tasks)` | Displays all tasks |
| Update | `tasks[index] = task` | Replaces an existing task |
| Delete | `tasks.pop(index)` | Removes a task by index |

**Important:** In-memory data is temporary. When the Flask application stops or restarts, the list is reset and the previously created tasks are lost.

### 8. JSON Data

JSON stands for JavaScript Object Notation. It is a lightweight format used to exchange data between applications.

Example:

```json
{
    "title": "Learn Flask",
    "completed": false
}
```

Flask provides methods to receive JSON data from an HTTP request and return JSON responses.

Example:

```python
from flask import request, jsonify

data = request.get_json()

return jsonify(data)
```

- `request.get_json()` reads JSON data sent by the client.
- `jsonify()` converts Python data into a JSON HTTP response.

### 9. Flask Routes and URL Parameters

Routes define the URLs through which clients access application functionality.

Example:

```python
@app.route("/tasks/<int:task_id>")
def get_task(task_id):
    return f"Task ID: {task_id}"
```

Here:
- `/tasks/1` is an example URL.
- `<int:task_id>` accepts an integer from the URL.
- The value is passed to the `get_task()` function.

### 10. HTTP Status Codes

HTTP status codes indicate whether an API request was successful or encountered an error.

| Status Code | Meaning | Usage |
|---|---|---|
| 200 | OK | Request completed successfully |
| 201 | Created | New task created successfully |
| 400 | Bad Request | Invalid request data |
| 404 | Not Found | Requested task does not exist |
| 500 | Internal Server Error | Server encountered an unexpected error |

These status codes help clients understand the result of an API request.

## **Algorithm**

1. Start the practical.
2. Install the Flask package using pip.
3. Create a Python file named `app.py`.
4. Import the required Flask components.
5. Create a Flask application object.
6. Create an empty Python list named `tasks` to store task records.
7. Define a variable to generate unique task IDs.
8. Create a POST endpoint `/tasks`:
   - Receive task details in JSON format.
   - Validate the task title.
   - Generate a unique task ID.
   - Create a task dictionary.
   - Add the task to the in-memory list.
   - Return the created task with an appropriate status code.
9. Create a GET endpoint `/tasks`:
   - Retrieve all tasks from the list.
   - Return the task list in JSON format.
10. Create a GET endpoint `/tasks/<task_id>`:
    - Accept the task ID from the URL.
    - Search for the task in the list.
    - Return the task if it exists.
    - Otherwise, return a task-not-found response.
11. Create a PUT endpoint `/tasks/<task_id>`:
    - Accept the task ID from the URL.
    - Receive updated task details in JSON format.
    - Search for the task in the list.
    - Update the task if it exists.
    - Otherwise, return a task-not-found response.
12. Create a DELETE endpoint `/tasks/<task_id>`:
    - Accept the task ID from the URL.
    - Search for the task in the list.
    - Delete the task if it exists.
    - Otherwise, return a task-not-found response.
13. Start the Flask development server.
14. Test all CRUD endpoints using an API testing tool.
15. Stop the Flask application.

## **Code**

### Step 1: Create Project Structure

Create a folder named `Flask-Task-API`.

Inside the folder, create the following files:

```text
Flask-Task-API/
│
├── app.py
└── requirements.txt
```

- `app.py` contains the Flask application and CRUD endpoints.
- `requirements.txt` contains the required external package.

### Step 2: Install Flask

Open the terminal inside the project folder and execute:

```bash
python -m pip install flask
```

### Step 3: Create requirements.txt

Add the following line:

```text
Flask
```

To install dependencies using this file:

```bash
python -m pip install -r requirements.txt
```

### Step 4: Create Flask Application (`app.py`)

```python
from flask import Flask, request, jsonify

# Create Flask application
app = Flask(__name__)

# In-memory list to store tasks
tasks = []

# Variable to generate unique task IDs
next_id = 1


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


# Home route
@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "message": "Welcome to Flask Task Management API"
    })


# Run Flask application
if __name__ == "__main__":

    app.run(debug=True)
```

### Step 5: Understand the API Endpoints

The application provides the following endpoints:

| Operation | HTTP Method | Endpoint | Purpose |
|---|---|---|---|
| Create | POST | `/tasks` | Add a new task |
| Read All | GET | `/tasks` | Retrieve all tasks |
| Read One | GET | `/tasks/1` | Retrieve task with ID 1 |
| Update | PUT | `/tasks/1` | Update task with ID 1 |
| Delete | DELETE | `/tasks/1` | Delete task with ID 1 |

The task ID in the examples is only illustrative. The application generates IDs automatically.

### Step 6: Run the Flask Application

Open the terminal inside the project folder and execute:

```bash
python app.py
```

Example output:

```text
 * Serving Flask app 'app'
 * Debug mode: on
 * Running on http://127.0.0.1:5000
```

The Flask development server is now running.

Open the following URL in a browser to check the home endpoint:

```text
http://127.0.0.1:5000/
```

Expected response:

```json
{
    "message": "Welcome to Flask Task Management API"
}
```

### Step 7: Test CRUD Operations

Use an API testing tool such as Postman to send HTTP requests to the Flask application.

**A. CREATE — Add a New Task**

- Method: `POST`
- URL: `http://127.0.0.1:5000/tasks`
- Body type: `raw`
- Format: `JSON`

Request body:

```json
{
    "title": "Complete Python Practical"
}
```

Expected response:

```json
{
    "id": 1,
    "title": "Complete Python Practical",
    "completed": false
}
```

Status code: `201 Created`

**B. CREATE — Add Another Task**

- Method: `POST`
- URL: `http://127.0.0.1:5000/tasks`

Request body:

```json
{
    "title": "Learn Flask Framework"
}
```

Expected response:

```json
{
    "id": 2,
    "title": "Learn Flask Framework",
    "completed": false
}
```

**C. READ — Retrieve All Tasks**

- Method: `GET`
- URL: `http://127.0.0.1:5000/tasks`

Expected response:

```json
[
    {
        "id": 1,
        "title": "Complete Python Practical",
        "completed": false
    },
    {
        "id": 2,
        "title": "Learn Flask Framework",
        "completed": false
    }
]
```

Status code: `200 OK`

**D. READ — Retrieve a Specific Task**

- Method: `GET`
- URL: `http://127.0.0.1:5000/tasks/1`

Expected response:

```json
{
    "id": 1,
    "title": "Complete Python Practical",
    "completed": false
}
```

**E. UPDATE — Modify an Existing Task**

- Method: `PUT`
- URL: `http://127.0.0.1:5000/tasks/1`
- Body type: `raw`
- Format: `JSON`

Request body:

```json
{
    "title": "Complete Flask Practical",
    "completed": true
}
```

Expected response:

```json
{
    "id": 1,
    "title": "Complete Flask Practical",
    "completed": true
}
```

Status code: `200 OK`

**F. DELETE — Remove an Existing Task**

- Method: `DELETE`
- URL: `http://127.0.0.1:5000/tasks/1`

Expected response:

```json
{
    "message": "Task deleted successfully"
}
```

Status code: `200 OK`

**G. READ — Verify Deleted Task**

- Method: `GET`
- URL: `http://127.0.0.1:5000/tasks/1`

Expected response:

```json
{
    "error": "Task not found"
}
```

Status code: `404 Not Found`

### Step 8: Test Invalid Requests

Try the following requests to understand API validation.

| Test | Request | Expected Result |
|---|---|---|
| Empty task title | `POST /tasks` with `{"title": ""}` | 400 Bad Request |
| Missing task | `GET /tasks/100` | 404 Not Found |
| Update missing task | `PUT /tasks/100` | 404 Not Found |
| Delete missing task | `DELETE /tasks/100` | 404 Not Found |

### Expected Result

The Flask application should:
- Start successfully on the local development server.
- Accept new tasks through a POST endpoint.
- Display all tasks through a GET endpoint.
- Display an individual task using its ID.
- Update an existing task through a PUT endpoint.
- Delete an existing task through a DELETE endpoint.
- Return appropriate JSON responses and HTTP status codes.

**Important:** All tasks are stored in a Python in-memory list. No database is used in this practical. The task records are lost when the application stops or restarts.

The practical is completed successfully when all four CRUD operations work correctly through the Flask API endpoints.