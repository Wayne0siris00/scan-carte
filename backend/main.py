from fastapi import FastAPI 

app = FastAPI()
@app.get("/api/hello")
def dictio():
    return{ "message" : "bonjour"}
