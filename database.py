

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-a971ae2ed1334d14bc6e71ef4bb5a9a5-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzA2MjU1NDcsInAiOnsicm9hIjp7Im5zIjpbImIyODY2MGRhLTMyZWYtNGMwMy1hZjhmLTE4MTAzY2I3NmJmYyJdfSwicnciOnsibnMiOlsiYjI4NjYwZGEtMzJlZi00YzAzLWFmOGYtMTgxMDNjYjc2YmZjIl19fSwicmlkIjoiMDhlZGEyZjEtMjU0MC00YjZhLWE0MTktM2FkOTIyNzhkNTMzIn0.JK5wfje5uODwtKsd0e5XCTWJZRA0jmvtIPPheHTlCTysEGnROdN8Fi1pU4Jd5V9tIBJBw92-3gtCM210X0hKBQ",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

