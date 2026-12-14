from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from sqlalchemy import select

from app.api.dependencies import get_db
from app.models.domain import Evaluador
from app.schemas.auth import LoginPinRequest

router = APIRouter(prefix="/auth", tags=["Autenticación por PIN"])

@router.post("/login-pin")
def login_con_pin(payload: LoginPinRequest, db: Session = Depends(get_db)):
    """Autentica al evaluador directamente mediante su PIN único de 6 dígitos."""
    pin_limpio = payload.pin.strip()
    stmt = select(Evaluador).where(Evaluador.codigo_acceso == pin_limpio)
    evaluador = db.scalars(stmt).first()

    if not evaluador:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="PIN de acceso inválido. Verifique el código en su escarapela o con la mesa de control."
        )

    return {
        "mensaje": "Autenticación exitosa",
        "evaluador": {
            "id": str(evaluador.id),
            "nombre_completo": evaluador.nombre_completo,
            "email": evaluador.email or f"pin_{pin_limpio}@innovatec.cba",
            "rol": evaluador.rol or "EVALUADOR"
        }
    }