from sqlalchemy import Column, Integer, String, DateTime,UniqueConstraint, ForeignKey
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.database import Base

class User(Base): 
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False)
    email = Column(String(100), unique=True, nullable=False)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    updated_at = Column(DateTime(timezone=True), onupdate=func.now())
    
    # Relationship to the Post model (uncomment when the Post model exists)
    # posts = relationship("Post", back_populates="author")
    
    
    
    __table_args__ = (
        UniqueConstraint('username', name='uq_username'),
        UniqueConstraint('email', name='uq_email'),
    )
    
    def __repr__(self):
        """string representation of the User object"""
        return f"<User(id={self.id}, username='{self.username}', email='{self.email}')>"
    
