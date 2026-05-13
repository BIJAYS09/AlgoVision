"""
Database models — PostgreSQL via SQLAlchemy.
Stores visualization sessions and step explanations for caching.
"""
from sqlalchemy import create_engine, Column, String, Integer, JSON, DateTime, Text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime
import os

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@localhost:5432/algoviz")

engine = create_engine(DATABASE_URL, pool_pre_ping=True)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class VisualizationSession(Base):
    """Stores a complete algorithm visualization run."""
    __tablename__ = "visualization_sessions"

    id            = Column(String, primary_key=True)          # UUID
    algorithm     = Column(String, nullable=False)
    category      = Column(String, nullable=False)
    user_query    = Column(Text, nullable=False)
    input_data    = Column(JSON, nullable=True)
    pseudocode    = Column(JSON, nullable=True)               # List[str]
    time_complexity  = Column(String, nullable=True)
    space_complexity = Column(String, nullable=True)
    explanation   = Column(Text, nullable=True)
    total_steps   = Column(Integer, nullable=True)
    execution_states = Column(JSON, nullable=True)
    created_at    = Column(DateTime, default=datetime.utcnow)


class StepExplanation(Base):
    """Cached AI explanations for individual steps (avoid re-generating)."""
    __tablename__ = "step_explanations"

    id          = Column(String, primary_key=True)   # "{algorithm}_{step}_{action}"
    algorithm   = Column(String, nullable=False)
    step        = Column(Integer, nullable=False)
    action      = Column(String, nullable=False)
    explanation = Column(Text, nullable=False)
    key_insight = Column(Text, nullable=True)
    created_at  = Column(DateTime, default=datetime.utcnow)


def create_tables():
    Base.metadata.create_all(bind=engine)


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
