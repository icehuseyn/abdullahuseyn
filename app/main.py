from fastapi import FastAPI

from app.database import engine
from app.models import Base

from app.routes.users import router as users_router
from app.routes.products import router as products_router
from app.routes.orders import router as orders_router
from app.routes.threat_report import router as threat_router

from app.middleware.logger import LoggingMiddleware

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Cloud E-commerce API",
    description="MAX 5 Final Project",
    version="1.0.0"
)

app.add_middleware(LoggingMiddleware)

app.include_router(users_router)
app.include_router(products_router)
app.include_router(orders_router)
app.include_router(threat_router)


@app.get("/")
def root():
    return {"message": "E-commerce API is running"}