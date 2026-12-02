from fastapi import APIRouter, HTTPException, Depends
from models.schemas import LoginRequest, TokenResponse, ChangePasswordRequest
from services import auth_service, db

router = APIRouter(prefix="/auth", tags=["Auth"])

@router.post("/login", response_model=TokenResponse)
def login(body: LoginRequest):
    user = auth_service.authenticate_user(body.email, body.password)
    if not user:
        raise HTTPException(status_code=401, detail="Credenziali non valide")
    gruppi = [user["access_group"]] if user.get("access_group") else []
    must_change = bool(user.get("must_change_password")) or auth_service.is_default_password(body.password)
    token = auth_service.create_token(
        {"sub": user["email"], "gruppi": gruppi, "must_change": must_change}
    )
    return TokenResponse(
        access_token=token,
        nome=user["nome"],
        cognome=user["cognome"],
        gruppi=gruppi,
        must_change_password=must_change,
    )

@router.post("/change-password")
def change_password(
    body: ChangePasswordRequest,
    current_user: dict = Depends(auth_service.get_current_user_pending),
):
    if not auth_service.authenticate_user(current_user["email"], body.password_attuale):
        raise HTTPException(status_code=400, detail="Password attuale non corretta")
    error = auth_service.password_policy_error(body.nuova_password, body.password_attuale)
    if error:
        raise HTTPException(status_code=400, detail=error)
    db.sm_update_access(
        current_user["access_email"],
        password_hash=auth_service.hash_password(body.nuova_password),
        must_change_password=False,
    )
    # nuovo token senza vincolo di cambio password: l'utente prosegue senza rifare il login
    token = auth_service.create_token(
        {"sub": current_user["email"], "gruppi": current_user["gruppi"], "must_change": False}
    )
    return {"message": "Password aggiornata con successo", "access_token": token}

@router.get("/me")
def me(current_user: dict = Depends(auth_service.get_current_user_pending)):
    return {
        "id": current_user["id"],
        "nome": current_user["nome"],
        "cognome": current_user["cognome"],
        "email": current_user["email"],
        "ruolo": current_user["ruolo"],
        "gruppi": current_user["gruppi"],
    }
