from fastapi import FastAPI, UploadFile  # outil permettant creation API et pour detecter que le parametre est un fichier envoyer 
from dotenv import load_dotenv # permet de charger ma clé qui ets dans un fichier non transmit sur github
from google import genai  #importation de google pour gemini

app = FastAPI()   # c'dst ici que je construit mon API vide pour le moment
load_dotenv()  # la fonction qui rends mon API disponible/utilisable pour mon programme
client = genai.Client() # lien qui nous relie a l'API gemini 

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
