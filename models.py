from sqlalchemy import Table, Column, Integer, String, Float, MetaData

metadata = MetaData()

products = Table(
    'products',
    metadata,
    Column('id', Integer, primary_key=True),
    Column('Название', String, nullable=False),
    Column('Цена', Float, nullable=False),
    Column('Количество', Integer, nullable=False)
)
