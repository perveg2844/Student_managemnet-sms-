from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base

DATABASE_URL = "postgresql+psycopg2://student_database_tfm1_user:ZfjqPw67GgOaLg0O8d2FMn5UaXD3BYgh@dpg-dcq9ma2jnfac73epo730-a.oregon-postgres.render.com/student_database_tfm1"
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

