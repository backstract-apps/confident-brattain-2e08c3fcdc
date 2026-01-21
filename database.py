

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-291b470070fa4653933285c19e617182-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Njg5OTM0ODksInAiOnsicm9hIjp7Im5zIjpbImE3YmMxMjY1LWUzMTUtNDRkMy1iYTA2LWU0ODAyZTU3MmFkYSJdfSwicnciOnsibnMiOlsiYTdiYzEyNjUtZTMxNS00NGQzLWJhMDYtZTQ4MDJlNTcyYWRhIl19fSwicmlkIjoiZmQyN2FiYmUtNjI5ZS00NDljLTlmMTgtYjMwNDVlNGY0NjkxIn0.AjRRtsncTUBvxKXeUiDOF7qBDCiBFAuFHMoBidekY5FN0gVFo0QF1cRhUPKQGYxx0gu6phuYVZDPtK2ngTXOAQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

