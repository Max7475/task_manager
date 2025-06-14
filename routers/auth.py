from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import HTTPBearer, OAuth2PasswordRequestForm, HTTPAuthorizationCredentials
from sqlalchemy.orm import Session
from passlib.context import CryptContext
from jose import JWTError, jwt
from datetime import datetime, timedelta
import models
from database import get_db

router = APIRouter()

# --- Configurations de sécurité ---
SECRET_KEY = "your-secret-key"  # Change ça en une vraie clé secrète
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")
oauth2_scheme = HTTPBearer()

# --- Fonctions utilitaires ---
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

def get_password_hash(password):
    return pwd_context.hash(password)

def authenticate_user(db: Session, username: str, password: str):
    user = db.query(models.User).filter(models.User.username == username).first()
    if not user:
        return False
    if not verify_password(password, user.hashed_password):
        return False
    return user

def create_access_token(data: dict, expires_delta: timedelta | None = None):
    to_encode = data.copy()
    expire = datetime.utcnow() + (expires_delta or timedelta(minutes=15))
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

# --- Route pour générer le token d'accès ---
@router.post("/token")
def login_for_access_token(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db)):
    user = authenticate_user(db, form_data.username, form_data.password)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Nom d'utilisateur ou mot de passe incorrect",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.username}, 
        expires_delta=access_token_expires
    )
    return {"access_token": access_token, "token_type": "bearer"}  # ✅ Virgule supprimée

# --- Fonction pour récupérer l'utilisateur connecté ---
def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(oauth2_scheme),
    db: Session = Depends(get_db)
):
    # Récupère le token sans le préfixe "Bearer"
    token = credentials.credentials
    
    # Nettoie le token au cas où il y aurait encore "Bearer " au début
    if token.startswith("Bearer "):
        token = token[7:]  # Supprime "Bearer " (7 caractères)
    
    print(f"Token nettoyé: {token[:50]}...")  # Affiche les 50 premiers caractères
    print(f"Longueur du token: {len(token)}")
    
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        username: str = payload.get("sub")
        print(f"Username extrait du token: {username}")
        
        if username is None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED, 
                detail="Token invalide - pas de username",
                headers={"WWW-Authenticate": "Bearer"}
            )
    except JWTError as e:
        print(f"Erreur JWT détaillée: {str(e)}")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail=f"Token invalide: {str(e)}",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    user = db.query(models.User).filter(models.User.username == username).first()
    if user is None:
        print(f"Utilisateur {username} non trouvé en base")
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, 
            detail="Utilisateur introuvable",
            headers={"WWW-Authenticate": "Bearer"}
        )
    
    print(f"Utilisateur authentifié: {user.username}")
    return user