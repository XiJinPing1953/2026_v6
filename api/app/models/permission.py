from app.models.base import BaseModel
from app import db

class Permission(BaseModel):
    __tablename__ = 'permissions'

    code = db.Column(db.String(50), unique=True, nullable=False)
    name = db.Column(db.String(100), nullable=False)
