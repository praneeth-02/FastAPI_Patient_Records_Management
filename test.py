from fastapi import FastAPI
app = FastAPI()

@app.get("/")
def hello_world():
    return {"message": "Hello, World"}

@app.get("/sai_praneeth")
def sai_praneeth():
   return {"message": "This is a FastAPI application created by Sai Praneeth."}
