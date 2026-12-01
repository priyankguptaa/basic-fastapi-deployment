from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{"message":"my applcation is live"}

@app.get("/about")
def about():
    return{
        "project":"basic concept",
        "status":"learning deployment"
    }

@app.get("/hello/{name}")
def hello(name:str):
    return{
        "messages":f"hello {name} !"
    }