from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from datetime import datetime

from database import get_db
from models.user import User
from models.transaction import Transaction
from schemas.transaction import TransactionCreate, TransactionUpdate, TransactionResponse
from auth.jwt_handler import get_current_user

router = APIRouter()


# ──────────────────────────────────────────────
# Helper: pastikan transaksi milik user yang login
# ──────────────────────────────────────────────
def get_transaction_or_404(
    transaction_id: int, db: Session, current_user: User
) -> Transaction:
    trx = (
        db.query(Transaction)
        .filter(Transaction.id == transaction_id, Transaction.owner_id == current_user.id)
        .first()
    )
    if not trx:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Transaksi dengan ID {transaction_id} tidak ditemukan",
        )
    return trx


# ──────────────────────────────────────────────
# CREATE
# ──────────────────────────────────────────────
@router.post(
    "/transactions",
    response_model=TransactionResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Tambah transaksi baru (protected)",
)
def create_transaction(
    trx_in: TransactionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    new_trx = Transaction(
        title=trx_in.title,
        amount=trx_in.amount,
        category=trx_in.category,
        description=trx_in.description,
        date=trx_in.date or datetime.utcnow(),
        owner_id=current_user.id,
    )
    db.add(new_trx)
    db.commit()
    db.refresh(new_trx)
    return new_trx


# ──────────────────────────────────────────────
# READ ALL (milik user yang login)
# ──────────────────────────────────────────────
@router.get(
    "/transactions",
    response_model=List[TransactionResponse],
    status_code=status.HTTP_200_OK,
    summary="Lihat semua transaksi milik user yang login (protected)",
)
def get_all_transactions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return (
        db.query(Transaction)
        .filter(Transaction.owner_id == current_user.id)
        .order_by(Transaction.date.desc())
        .all()
    )


# ──────────────────────────────────────────────
# READ ONE
# ──────────────────────────────────────────────
@router.get(
    "/transactions/{transaction_id}",
    response_model=TransactionResponse,
    status_code=status.HTTP_200_OK,
    summary="Lihat detail satu transaksi (protected)",
)
def get_transaction(
    transaction_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    return get_transaction_or_404(transaction_id, db, current_user)


# ──────────────────────────────────────────────
# UPDATE
# ──────────────────────────────────────────────
@router.put(
    "/transactions/{transaction_id}",
    response_model=TransactionResponse,
    status_code=status.HTTP_200_OK,
    summary="Update transaksi (protected)",
)
def update_transaction(
    transaction_id: int,
    trx_in: TransactionUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    trx = get_transaction_or_404(transaction_id, db, current_user)

    update_data = trx_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(trx, field, value)

    db.commit()
    db.refresh(trx)
    return trx


# ──────────────────────────────────────────────
# DELETE
# ──────────────────────────────────────────────
@router.delete(
    "/transactions/{transaction_id}",
    status_code=status.HTTP_200_OK,
    summary="Hapus transaksi (protected)",
)
def delete_transaction(
    transaction_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user),
):
    trx = get_transaction_or_404(transaction_id, db, current_user)
    db.delete(trx)
    db.commit()
    return {"message": f"Transaksi ID {transaction_id} berhasil dihapus"}
