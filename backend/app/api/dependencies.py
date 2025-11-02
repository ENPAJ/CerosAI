from fastapi import Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.api.routes.auth import get_current_user
from app.core.role import ADMIN, MANAGER, STAFF, OWNER
from app.db.session import SessionLocal

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

def admin_required(current_user = Depends(get_current_user)):
    if current_user.role != ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Action réservée aux administrateurs"
        )
    return current_user

# Vérifie si l'utilisateur est manager
def manager_required(current_user=Depends(get_current_user)):
    if current_user.role not in [ADMIN, MANAGER]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès réservé aux managers et administrateurs."
        )
    return current_user

# Vérifie si l'utilisateur est staff
def staff_required(current_user=Depends(get_current_user)):
    if current_user.role not in [ADMIN, MANAGER, STAFF]:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès réservé au personnel autorisé."
        )
    return current_user

# Vérifie si l'utilisateur est le propriétaire
def owner_required(current_user=Depends(get_current_user)):
    if current_user.role != OWNER:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Accès réservé au propriétaire de l’établissement."
        )
    return current_user
