from fastapi import APIRouter
from app.api.routes import upload, teacher, student, admin
from app.api.routes import auth

api_router = APIRouter()

api_router.include_router(auth.router, prefix="/auth", tags=["Auth"])
api_router.include_router(upload.router, prefix="/upload", tags=["Upload"])
api_router.include_router(teacher.router, prefix="/teacher", tags=["Teacher"])
api_router.include_router(student.router, prefix="/student", tags=["Student"])
api_router.include_router(admin.router, prefix="/admin")