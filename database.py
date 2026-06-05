

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-2aca3fe74e964ba0b934ee46fe4a57b9-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3ODA2NzA5MjksInAiOnsicm9hIjp7Im5zIjpbIjAxOWU5ODQyLTBkMDEtNzBmNS1hZDc1LWFjNzY4MzExNDcyYiJdfSwicnciOnsibnMiOlsiMDE5ZTk4NDItMGQwMS03MGY1LWFkNzUtYWM3NjgzMTE0NzJiIl19fSwicmlkIjoiZGUzNzhjYjktMjk1Ny00NDIyLWI2Y2QtZThjNGFiMDY5YTlhIn0.bfKLZaABpZl1fGqvdNhldlFsHRD8x9z4dMmD18bd6LosikBO1mda7XqJYBu6tCGiwN5pXJ0elUZzVJP5LChuBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

