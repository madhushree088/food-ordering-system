
from fastapi import FastAPI, HTTPException  # type: ignore[import-not-found]
from pydantic import BaseModel

app = FastAPI()

class Food(BaseModel):
    name: str
    price: float
    category: str

foods = {}
food_id = 1

@app.get("/")
def home():
    return {"message": "Online Food Ordering System"}

@app.post("/foods")
def add_food(food: Food):
    global food_id

    foods[food_id] = food
    result = {"id": food_id, "food": food}
    food_id += 1

    return result

@app.get("/foods")
def view_foods():
    return foods

@app.get("/foods/{id}")
def search_food(id: int):
    if id not in foods:
        raise HTTPException(status_code=404, detail="Food not found")

    return foods[id]

@app.put("/foods/{id}")
def update_price(id: int, price: float):
    if id not in foods:
        raise HTTPException(status_code=404, detail="Food not found")

    food = foods[id]

    foods[id] = Food(
        name=food.name,
        price=price,
        category=food.category
    )

    return {"message": "Price updated", "food": foods[id]}

@app.delete("/foods/{id}")
def delete_food(id: int):
    if id not in foods:
        raise HTTPException(status_code=404, detail="Food not found")

    del foods[id]

    return {"message": "Food deleted successfully"}
