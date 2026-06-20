from fastapi import FastAPI
app = FastAPI()


@app.get("/")
def read_root():
    url = 'https://api.openweathermap.org/data/2.5/weather/?lat=40.8&lon=-74&appid=2563fbd21b629c5edc33e1c5fa83d6ba&units=imperial'
    response=requests.get(url)
    data1=response.json()

    return data1


@app.get("/items/{item_id}")
def read_item(item_id: int, q: str | None = None):
    return {"item_id": item_id, "q": q}
import requests;









