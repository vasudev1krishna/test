from fastapi import FastAPI

app = FastAPI(title = "Test")

@app.get('/')
def get():
    return {"mesaage" : "This is my first TEST"}
