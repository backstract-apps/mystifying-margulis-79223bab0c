

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-2d14370d128e4b7185dd6e3d338e2ccd-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3Nzg1MTI3ODYsInAiOnsicm9hIjp7Im5zIjpbIjAxOWUxNzlmLTRmMDEtN2M4NS1iOGVhLWU1ZjY0MjNkZTM5NiJdfSwicnciOnsibnMiOlsiMDE5ZTE3OWYtNGYwMS03Yzg1LWI4ZWEtZTVmNjQyM2RlMzk2Il19fSwicmlkIjoiYWUxM2Q3ZjQtZDNhNy00NjFjLWE0M2ItYjEyMjE5YzBiYzRjIn0.e2Ogrb4fbto50ch4o6Hl8Sgg3FYEXkSxP-vZHQWCCR1UYHNZvRec-2f76pi-C6VFzf2TQwLeQvbkc8sYISu_Dg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

