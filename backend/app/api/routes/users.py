from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from app.db.session import get_db
from app.models.user import User
from app.api.dependencies import admin_required
from app.schemas.user_schema import UserCreate, UserRead
from app import crud
from app.core.security import SECRET_KEY, ALGORITHM

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/token")

router = APIRouter(prefix="/users", tags=["Users"])


# --- Dépendance pour obtenir l'utilisateur courant ---
def get_current_user(token: str = Depends(oauth2_scheme), db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        email = payload.get("sub")
        if email is None:
            raise HTTPException(status_code=401, detail="Token invalide")
    except JWTError:
        raise HTTPException(status_code=401, detail="Token invalide")

    user = db.query(User).filter(User.email == email).first()
    if user is None:
        raise HTTPException(status_code=401, detail="Utilisateur introuvable")
    return user


# --- ROUTES ---

## 1️⃣ Récupérer l'utilisateur connecté
@router.get("/me", response_model=UserRead)
def read_current_user(current_user: User = Depends(get_current_user)):
    return current_user


## 2️⃣ Créer un utilisateur (admin uniquement)
@router.post("/", response_model=UserRead, dependencies=[Depends(admin_required)])
def create_user(user: UserCreate, db: Session = Depends(get_db)):
    existing_user = db.query(User).filter(User.email == user.email).first()
    if existing_user:
        raise HTTPException(status_code=400, detail="Email déjà utilisé")
    return crud.user.create_user(db=db, user=user)


## 3️⃣ Lire tous les utilisateurs (admin uniquement)
@router.get("/", response_model=list[UserRead], dependencies=[Depends(admin_required)])
def read_users(skip: int = 0, limit: int = 100, db: Session = Depends(get_db)):
    return crud.user.get_users(db, skip=skip, limit=limit)


## 4️⃣ Lire un utilisateur spécifique (admin uniquement)
@router.get("/{user_id}", response_model=UserRead, dependencies=[Depends(admin_required)])
def read_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.user.get_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    return db_user


## 5️⃣ Supprimer un utilisateur (admin uniquement)
@router.delete("/{user_id}", dependencies=[Depends(admin_required)])
def delete_user(user_id: int, db: Session = Depends(get_db)):
    db_user = crud.user.delete_user(db, user_id=user_id)
    if db_user is None:
        raise HTTPException(status_code=404, detail="Utilisateur non trouvé")
    return {"message": f"Utilisateur {user_id} supprimé"}


## 6️⃣ Exemple de route réservée aux admins
@router.get("/admin/test", dependencies=[Depends(admin_required)])
def read_all_users_admin(current_user: User = Depends(get_current_user)):
    return {"message": f"Bonjour {current_user.name}, vous êtes admin et pouvez accéder à cette route"}
