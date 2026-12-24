from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def greet():
    return {"message": "hello"}

@app.get("/products/{product_id}")
def get_prod(product_id: int):
    return {
        "product_id" : product_id,
        "name" : "laptop"
    }