# Import the tools we need from the FastAPI package.
# FastAPI = the app class, HTTPException = lets us return errors (like 404), status = named HTTP codes.
from fastapi import FastAPI, HTTPException, status

# Pydantic is installed automatically with FastAPI.
# BaseModel = base class for data shapes that get validated, Field = adds rules (like min/max length).
from pydantic import BaseModel, Field

# Create the app object. uvicorn runs this object (that's the "app" in "fastApi:app").
# The title shows up at the top of the /docs page.
app = FastAPI(title="Todo Practice API")


# ---- Models -------------------------------------------------------------
# A model describes the shape of the data and validates it automatically.

class TodoIn(BaseModel):
    """What the client sends."""
    # title is required, must be a string, and must be 1 to 100 characters long.
    title: str = Field(min_length=1, max_length=100)
    # done is optional. If the client doesn't send it, it defaults to False.
    done: bool = False


# Todo inherits title and done from TodoIn and adds one more field: id.
# The client never sends an id, the server creates it.
class Todo(TodoIn):
    """What the API returns: the input fields plus a server-generated id."""
    id: int


# ---- Storage (SHORTCUT: in-memory, lost on restart) ---------------------
# A dictionary that maps an id (int) to a Todo. It starts empty.
# Everything here disappears when the server restarts.
todos: dict[int, Todo] = {}

# The id that the next created todo will get.
next_id = 1


# A helper used by several endpoints so the "not found" logic lives in one place.
def get_or_404(todo_id: int) -> Todo:
    # .get() returns the Todo, or None if the key doesn't exist (no crash).
    todo = todos.get(todo_id)
    if todo is None:
        # Raising HTTPException stops the function and sends a 404 response
        # with the body {"detail": "Todo not found"}.
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Todo not found")
    return todo


# ---- CRUD endpoints -----------------------------------------------------

# CREATE.
# The decorator says: "when a POST request arrives at /todos, run the function below."
# response_model=Todo -> the response is shaped like Todo.
# status_code=201 -> success returns 201 Created instead of the default 200.
@app.post("/todos", response_model=Todo, status_code=status.HTTP_201_CREATED)
def create_todo(payload: TodoIn):
    # payload: TodoIn means FastAPI reads the JSON body, validates it against TodoIn,
    # and hands us a ready object. Bad input never reaches this line (it returns 422).

    # next_id is defined outside this function. Because we change it below,
    # Python needs this line. Without it you'd get an UnboundLocalError.
    global next_id

    # payload.model_dump() turns the model into a dict: {"title": "...", "done": False}
    # The ** unpacks that dict into keyword arguments, so this line is the same as:
    #   Todo(id=next_id, title=payload.title, done=payload.done)
    todo = Todo(id=next_id, **payload.model_dump())

    # Store it in the dictionary under its id.
    todos[todo.id] = todo

    # Move the counter forward so the next todo gets a new id.
    next_id += 1

    # FastAPI converts the Todo object to JSON for the response.
    return todo


# READ ALL.
# GET /todos returns a list of Todo objects (list[Todo]).
@app.get("/todos", response_model=list[Todo])
def list_todos():
    # todos.values() gives all the Todo objects; list() turns them into a list.
    return list(todos.values())


# READ ONE.
# {todo_id} in the path is a variable. For GET /todos/3, todo_id is 3.
# The type hint int makes FastAPI convert it, and /todos/abc returns 422.
@app.get("/todos/{todo_id}", response_model=Todo)
def read_todo(todo_id: int):
    # Returns the todo, or raises the 404 from the helper.
    return get_or_404(todo_id)


# UPDATE (full replace).
# This function takes two inputs: todo_id from the URL and payload from the JSON body.
@app.put("/todos/{todo_id}", response_model=Todo)
def replace_todo(todo_id: int, payload: TodoIn):
    # Called only to check the todo exists. It raises 404 if not.
    # We don't need its return value here.
    get_or_404(todo_id)

    # Build a new Todo that keeps the same id but uses the new title/done values.
    todo = Todo(id=todo_id, **payload.model_dump())

    # Overwrite the old entry.
    todos[todo_id] = todo
    return todo


# DELETE.
# 204 means "success, and there is no response body."
@app.delete("/todos/{todo_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_todo(todo_id: int):
    # Make sure it exists first (404 if not).
    get_or_404(todo_id)

    # Remove the key and its value from the dictionary.
    # No return needed because the response body is empty.
    del todos[todo_id]