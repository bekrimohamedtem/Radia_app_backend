# Radia Backend API

API FastAPI pour l'application Radia - Gestion de commandes de produits.

## Installation

1. Créer un environnement virtuel Python :
```bash
python -m venv venv
```

2. Activer l'environnement virtuel :
- Sur Windows :
```bash
venv\Scripts\activate
```
- Sur Linux/Mac :
```bash
source venv/bin/activate
```

3. Installer les dépendances :
```bash
pip install -r requirements.txt
```

4. Créer un fichier `.env` à la racine du projet avec les variables suivantes :
```env
SUPABASE_URL=https://your-project.supabase.co
SUPABASE_KEY=your-supabase-anon-key
TWILIO_ACCOUNT_SID=your-twilio-account-sid
TWILIO_AUTH_TOKEN=your-twilio-auth-token
TWILIO_WHATSAPP_FROM=whatsapp:+14155238886
ADMIN_WHATSAPP=whatsapp:+213540810798
```

## Lancement

Pour lancer le serveur de développement :
```bash
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

L'API sera accessible à :
- API : http://localhost:8000
- Documentation interactive (Swagger) : http://localhost:8000/docs
- Documentation alternative (ReDoc) : http://localhost:8000/redoc

## Endpoints

### Commandes
- `POST /api/orders` - Crée une nouvelle commande

### Utilitaires
- `GET /` - Message de bienvenue
- `GET /api/health` - Vérification de l'état de l'API

## Notes

- Les secrets (clés API) doivent être stockés dans le fichier `.env` qui n'est pas versionné.
- CORS est configuré pour permettre les requêtes depuis `localhost:3000`.

