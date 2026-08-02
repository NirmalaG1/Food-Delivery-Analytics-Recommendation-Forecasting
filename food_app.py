from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import joblib

app = FastAPI()


frequent_items = joblib.load("frequent_items.pkl")

class ItemRequest(BaseModel):
    item_name: str

@app.get("/")
def home():
    return {"message": "Recommendation System API is running!"}

@app.post("/recommend")
def recommend(request: ItemRequest):
    item_name = request.item_name


    
    matches = frequent_items[
        frequent_items["itemsets"].apply(lambda x: item_name in x and len(x) > 1)
    ]
    
    sorted_matches = matches.sort_values(by="support", ascending=False)
    
    recommendations = []
    for itemset in sorted_matches["itemsets"]:
        for item in itemset:
            if item != item_name and item not in recommendations:
                recommendations.append(item)
                
   
    return {
        "item_name": item_name,
        "recommendations": recommendations[:3]
    }