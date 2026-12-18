from datetime import date

from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_current_user
from app.models.contract import Contract
from app.models.user import User
from app.schemas.contract import ContractRead, ContractWrite, ContractUpdate, ContractDelete
from app.db.session import get_db

router = APIRouter()

def _check_date_order(start_date: date, end_date: date | None) -> None:
    if end_date is not None and end_date < start_date:
        raise HTTPException(status_code=422, detail="end_date must not be before start_date")

@router.get("/", response_model=list[ContractRead])
async def get_contracts(db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    contracts = db.query(Contract).filter(Contract.user_id == current_user.id).all()

    return [ContractRead.model_validate(contract) for contract in contracts]

@router.get("/{contract_id}", response_model=ContractRead)
async def get_contract(contract_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    contract = db.query(Contract).filter(
        Contract.id == contract_id,
        Contract.user_id == current_user.id,
    ).first()

    if contract is None:
        raise HTTPException(status_code=404, detail="Contract not found")
    return ContractRead.model_validate(contract)

@router.post("/", response_model=ContractRead)
async def post_contract(request: ContractWrite, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    _check_date_order(request.start_date, request.end_date)

    contract = Contract(
        title = request.title,
        start_date = request.start_date,
        end_date = request.end_date,
        weekly_hours = request.weekly_hours,
        description = request.description,
        user_id = current_user.id,
    )

    try:
        db.add(contract)
        db.commit()

    except Exception:
        db.rollback()
        raise HTTPException(status_code=500, detail="Failed to create contract")

    db.refresh(contract)

    return ContractRead.model_validate(contract)

@router.patch("/{contract_id}", response_model=ContractRead)
async def update_contract(contract_id: int, request: ContractUpdate, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    old_contract = db.query(Contract).filter(
        Contract.id == contract_id,
        Contract.user_id == current_user.id,
    ).first()

    if old_contract is None:
        raise HTTPException(status_code=404, detail=f"No contract with {contract_id} found!")

    if request.start_date is not None or request.end_date is not None:
        _check_date_order(
            request.start_date or old_contract.start_date,
            request.end_date or old_contract.end_date,
        )

    old_contract.title = request.title if request.title is not None else old_contract.title
    old_contract.start_date = request.start_date if request.start_date is not None else old_contract.start_date
    old_contract.end_date = request.end_date if request.end_date is not None else old_contract.end_date
    old_contract.weekly_hours = request.weekly_hours if request.weekly_hours is not None else old_contract.weekly_hours
    old_contract.description = request.description if request.description is not None else old_contract.description

    db.commit()
    db.refresh(old_contract)
    return ContractRead.model_validate(old_contract)

@router.delete("/{contract_id}")
async def delete_contract(contract_id: int, delete_entries: bool = False, db: Session = Depends(get_db), current_user: User = Depends(get_current_user)):
    contract = db.query(Contract).filter(
        Contract.id == contract_id,
        Contract.user_id == current_user.id,
    ).first()

    if contract is None:
        raise HTTPException(status_code=404, detail=f"No contract with {contract_id} found!")

    for entry in contract.time_entries:
        if not delete_entries:
            entry.contract_id = None
        else:
            db.delete(entry)

    db.delete(contract)
    db.commit()

    return {"status": 200, "detail": f"Contract with id {contract_id} was successfully deleted."}
