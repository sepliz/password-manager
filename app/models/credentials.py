from sqlalchemy import Column, Integer, String, ForeignKey, LargeBinary
from app.core.database import Base

class Credantial(Base):
    __tablename__ = "credentials"

    id = Column(Integer, primary_key=True, index = True)
    owner_id = Column(Integer, ForeignKey("users.id"), nullable=False)
    service_name = Column(String, nullable=False)
    username = Column(String, nullable=False)
    encrypted_password = Column(LargeBinary, nullable=False)
    none = Column(LargeBinary, nullable=False)
    