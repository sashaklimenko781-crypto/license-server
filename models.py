from sqlalchemy import Column, Integer, String, Boolean
from database import Base

class License(Base):
    __tablename__ = "licenses"

    id = Column(Integer, primary_key=True)
    key = Column(String, unique=True)
    email = Column(String)
    plan = Column(String)
    hwid = Column(String, nullable=True)
    is_active = Column(Boolean, default=True)
    
