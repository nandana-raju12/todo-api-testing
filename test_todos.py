import requests

BASE_URL = "https://jsonplaceholder.typicode.com"

# Test 1: Get all todos
def test_get_all_todos():
    response = requests.get(f"{BASE_URL}/todos")
    assert response.status_code == 200
    todos = response.json()
    assert len(todos) > 0
    print(f"Total todos: {len(todos)}")

# Test 2: Get a single todo by ID
def test_get_todo_by_id():
    response = requests.get(f"{BASE_URL}/todos/1")
    assert response.status_code == 200
    todo = response.json()
    assert todo["id"] == 1
    assert "title" in todo

# Test 3: Get todo with invalid ID (negative test)
def test_get_invalid_todo():
    response = requests.get(f"{BASE_URL}/todos/99999")
    assert response.status_code == 404

# Test 4: Create a new todo
def test_create_todo():
    new_todo = {
        "title": "Learn API Testing",
        "completed": False,
        "userId": 1
    }
    response = requests.post(f"{BASE_URL}/todos", json=new_todo)
    assert response.status_code == 201
    created = response.json()
    assert created["title"] == "Learn API Testing"

# Test 5: Update a todo
def test_update_todo():
    updated_todo = {
        "title": "Updated Todo",
        "completed": True,
        "userId": 1
    }
    response = requests.put(f"{BASE_URL}/todos/1", json=updated_todo)
    assert response.status_code == 200
    updated = response.json()
    assert updated["title"] == "Updated Todo"

# Test 6: Delete a todo
def test_delete_todo():
    response = requests.delete(f"{BASE_URL}/todos/1")
    assert response.status_code == 200