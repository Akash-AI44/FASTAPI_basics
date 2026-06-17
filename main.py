from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def home():
    return "Welcome to the FASTAPI series!"


@app.get("/contact")
def contact():
    return "You can connect us any time"


@app.get("/item/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}


@app.get("/hello/{name}")
def say_hello(name: str):
    return {"message": f"Hello, {name}!"}


@app.get("/sum")
def summation(a: int, b: int):
    return f"addition of {a}+{b} = {a + b}"


@app.get("/multiply")
def multiplication(a: int, b: int):
    return f"Product of {a}*{b} is {a*b}"


@app.get("/square")
def Square(a: int):
    return f"square of {a} is {a*a}"
