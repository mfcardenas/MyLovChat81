from typing import Dict, Any

from sqlalchemy import Column, Integer, String, JSON, UniqueConstraint

from .database import Base


class Profile(Base):
    __tablename__ = "profiles"
    __table_args__ = (UniqueConstraint("name", name="uq_profiles_name"),)

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(255), nullable=False)
    model = Column(String(255), nullable=False)
    system_prompt = Column(String, nullable=True)
    parameters = Column(JSON, nullable=True)

    def to_dict(self) -> Dict[str, Any]:
        return {
            "id": self.id,
            "name": self.name,
            "model": self.model,
            "system_prompt": self.system_prompt,
            "parameters": self.parameters or {},
        }
