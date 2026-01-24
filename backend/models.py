# Database Models for Proof-of-Qualia: Defines tables and relationships.

from sqlalchemy import Column, Integer, String, Boolean, Float, JSON, TIMESTAMP, ForeignKey
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import relationship
import datetime

Base = declarative_base()

class User(Base):
    __tablename__ = 'users'
    id = Column(Integer, primary_key=True)
    user_id = Column(String, unique=True, nullable=False)
    wallet_address = Column(String)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)
    proofs = relationship("QualiaProof", back_populates="user")

class QualiaProof(Base):
    __tablename__ = 'qualia_proofs'
    id = Column(Integer, primary_key=True)
    user_id = Column(String, ForeignKey('users.user_id'))
    proof_hash = Column(String, nullable=False)
    neural_data = Column(JSON)
    minted = Column(Boolean, default=False)
    tx_hash = Column(String)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)
    user = relationship("User", back_populates="proofs")

class AITrainingLog(Base):
    __tablename__ = 'ai_training_logs'
    id = Column(Integer, primary_key=True)
    model_version = Column(String)
    accuracy = Column(Float)
    training_data = Column(JSON)
    created_at = Column(TIMESTAMP, default=datetime.datetime.utcnow)
