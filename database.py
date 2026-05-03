from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

db_url = 'postgresql://postgres:your_password@localhost:5432/fastapi'

engine = create_engine(db_url)
# engine is used to connect to db
session = sessionmaker(autocommit= False,autoflush=False,bind=engine)



