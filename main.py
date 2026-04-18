from database import Base, engine
from models import user, transaction  # noqa: F401 - import agar model terdaftar

Base.metadata.create_all(bind=engine)

from fastapi import FastAPI
from routers import user as user_router
from routers import transaction as transaction_router

app = FastAPI(
    title="Personal Expense Tracker API",
    description="RESTful API untuk melacak pengeluaran pribadi. Dukung autentikasi JWT, manajemen user, dan CRUD transaksi.",
    version="1.0.0",
)

app.include_router(user_router.router, prefix="/api/v1", tags=["Auth & User"])
app.include_router(transaction_router.router, prefix="/api/v1", tags=["Transactions"])


@app.get("/", tags=["Root"])
def root():
    return {
        "message": "Welcome to Personal Expense Tracker API",
        "docs": "/docs",
        "version": "1.0.0",
    }
