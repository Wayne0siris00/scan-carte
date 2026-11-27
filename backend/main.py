from fastapi import FastAPI, UploadFile  #j'appelle mon API FASTAPI 
from dotenv import load_dotenv
load_dotenv()
from google import genai
client = genai.Client()
app = FastAPI()
@app.get("/api/hello")
def dictio():
    return{ "message" : "bonjour"}

@app.post("/api/scan")
def scan_app(photo: UploadFile):
    return { "nom": photo.filename, "type" :photo.content_type}

@app.get("/api/test-ia")
def test_ia():
    try:
        reponse = client.models.generate_content(
        model="gemini-3.8-flash",
        contents=" salut G ")
        return { "reponse_Gemini" :reponse.text}
    except Exception:  
        return {"erreur": "calcul impossible"}
