from fastapi import FastAPI, UploadFile 

app = FastAPI()
@app.get("/api/hello")
def dictio():
    return{ "message" : "bonjour"}

@app.post("/api/scan")
def scan_app(photo: UploadFile):
    return { "nom": photo.filename, "type" :photo.content_type}
