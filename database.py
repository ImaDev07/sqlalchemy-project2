from sqlalchemy import create_engine, select
from models import metadata, products

engine = create_engine("sqlite:///products.db")
metadata.create_all(engine)

with engine.connect() as conn:
    result = conn.execute(select(products)).fetchall()
    if not result:
        conn.execute(products.insert(), [
            {'Название': 'Ноутбук', 'Цена': 98900, 'Количество': 10},
            {'Название': 'Смартфон', 'Цена': 45000, 'Количество': 25},
            {'Название': 'Планшет', 'Цена': 30990, 'Количество': 15},
        ])
        conn.commit()
