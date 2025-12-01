from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from supabase import create_client
from fastapi.middleware.cors import CORSMiddleware
from twilio.rest import Client
import os
from dotenv import load_dotenv

# Charger les variables d'environnement
load_dotenv()

# ------------------- FastAPI & CORS -------------------
app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],  # ton frontend
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ------------------- Supabase -------------------
SUPABASE_URL = os.getenv("SUPABASE_URL")
SUPABASE_KEY = os.getenv("SUPABASE_KEY")
supabase = create_client(SUPABASE_URL, SUPABASE_KEY)

# ------------------- Twilio -------------------
TWILIO_ACCOUNT_SID = os.getenv("TWILIO_ACCOUNT_SID")
TWILIO_AUTH_TOKEN = os.getenv("TWILIO_AUTH_TOKEN")
TWILIO_WHATSAPP_FROM = os.getenv("TWILIO_WHATSAPP_FROM", "whatsapp:+14155238886")
ADMIN_WHATSAPP = os.getenv("ADMIN_WHATSAPP", "whatsapp:+213540810798")
client_twilio = Client(TWILIO_ACCOUNT_SID, TWILIO_AUTH_TOKEN)

# ------------------- Modèle de commande -------------------
class Commande(BaseModel):
    fullname: str
    phone: str
    gout: str
    quantity: int
    price: float
    region: str

# ------------------- Routes -------------------
@app.get("/")
def root():
    return {"message": "Bienvenue sur l'API Radia", "version": "1.0.0"}

@app.post("/api/orders")
def create_order(order: Commande):
    try:
        # Convertir le modèle Pydantic en dictionnaire
        order_dict = order.model_dump()
        
        # Ajouter la commande dans Supabase
        response = supabase.table("orders").insert(order_dict).execute()

        # ------------------- Envoyer WhatsApp à l'admin -------------------
        client_twilio.messages.create(
            from_=TWILIO_WHATSAPP_FROM,
            to=ADMIN_WHATSAPP,
            body=f"Nouvelle commande reçue !\nClient: {order.fullname}\nTéléphone: {order.phone}\nProduit: {order.quantity} x {order.gout}\nPrix: {order.price} DZD\nRégion: {order.region}"
        )

        return {"message": "Commande créée et admin notifié par WhatsApp", "order": response.data}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

