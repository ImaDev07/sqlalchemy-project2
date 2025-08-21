from sqlalchemy import select
from database import engine
from models import products

def get_products():
    with engine.connect() as conn:
        result = conn.execute(select(products)).fetchall()
        return result
