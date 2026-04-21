from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def greet():
    return("Welcome to Pooja's Telusko fastAPI learning...")
