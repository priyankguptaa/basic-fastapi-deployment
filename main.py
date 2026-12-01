from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return{
        "message": "automatic deployment is working",
        "version": "4.0"
        }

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