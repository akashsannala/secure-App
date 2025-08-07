import sqlite3
from sqlalchemy import Column, Integer, String, DateTime, create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from datetime import datetime

# # SQLAlchemy setup
# engine = create_engine('sqlite:///database.db', echo=True)
# Base = declarative_base()

# # ORM Models
# class Challenge(Base):
#     __tablename__ = 'challenges'
#     id = Column(Integer, primary_key=True)
#     difficulty = Column(String, nullable=False)
#     date_created = Column(DateTime, default=datetime.utcnow)
#     created_by = Column(String, nullable=False)
#     title = Column(String, nullable=False)
#     options = Column(String, nullable=False)  # Consider JSON later
#     correct_answer_id = Column(Integer, nullable=False)
#     explanation = Column(String, nullable=False)

# class ChallengeQuota(Base):
#     __tablename__ = 'challenge_quotas'
#     id = Column(Integer, primary_key=True)
#     user_id = Column(String, nullable=False, unique=True)
#     quota_remaining = Column(Integer, nullable=False, default=50)
#     last_reset_date = Column(DateTime, default=datetime.utcnow)

# # Create tables
# Base.metadata.create_all(engine)

# # Session factory
# SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# def get_db():
#     db = SessionLocal()
#     try:
#         yield db
#     finally:
#         db.close()

# Check tables in the database
conn = sqlite3.connect('database.db')
cursor = conn.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
tables = cursor.fetchall()
for table in tables:
    print(table[0])
conn.close()
