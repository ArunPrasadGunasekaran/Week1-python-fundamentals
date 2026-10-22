from fastapi import FastAPI
from sqlalchemy import create_engine, text
from dotenv import load_dotenv
import os

load_dotenv()

db_url = os.getenv("URL")
engine = create_engine(db_url)

app = FastAPI()


@app.get("/products")
def get_products():
    with engine.connect() as connection:
        result = connection.execute(
            text("""
                SELECT product_id, product_name, price, stock, is_active
                FROM products
                ORDER BY product_id
            """)
        )
        products = []
        for row in result:
            product=dict(row._mapping)
            products.append(product)


    return {"products": products}
