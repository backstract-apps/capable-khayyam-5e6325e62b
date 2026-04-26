

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

engine = create_engine(
     "sqlite+libsql:///embedded.db",
     connect_args={
         "sync_url": "libsql://coll-7b9f91a99c6f48beafc20d38fea7bfd4-mayson.aws-ap-south-1.turso.io",
         "auth_token": "eyJhbGciOiJFZERTQSIsInR5cCI6IkpXVCJ9.eyJpYXQiOjE3NzcxODg1ODgsInAiOnsicm9hIjp7Im5zIjpbIjAxOWRjOGIxLWE5MDEtNzFhYi05YmFjLTk5OTQ0ZmJjYzE5NSJdfSwicnciOnsibnMiOlsiMDE5ZGM4YjEtYTkwMS03MWFiLTliYWMtOTk5NDRmYmNjMTk1Il19fSwicmlkIjoiYWRlODQ3NTctNTcxZi00YzQ3LTkxYTMtNzUxYjZlMGE3ZDYzIn0.3WuaXRvjV5W1gYg_HI8dBFAK_1zAs40ckkpxj4tAIRIWf2JthTxFpvTP012gOfig7RuGNMh_Y9wpv1rfcqx0Cg",
     },
)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine, expire_on_commit=False)
Base = declarative_base()

