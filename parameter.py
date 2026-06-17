from fastapi import FastAPI, Request
from MockData import products

app = FastAPI()


@app.get("/")
def home():
    return "Welcome to the learning path of fastapi framework"


@app.get("/products")
def get_products():
    return products


@app.get("/greet")
def greet_user(request: Request):
    query_params = dict(request.query_params)

    return {
        "greet": f"Hello {query_params.get("name")}, Your age is {query_params.get("age")}"
    }
