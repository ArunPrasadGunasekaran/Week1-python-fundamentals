from sqlalchemy import create_engine , text
from dotenv import load_dotenv
import os
load_dotenv()

db_url=os.getenv("URL")
user_product=str(input("Enter product name:"))
user_price=int(input("Enter product price:"))
user_stock=int(input("Enter product stock:"))

engine = create_engine(db_url)

with engine.begin() as connection:
    connection.execute(text("INSERT into products (product_name,price,stock) "
                               "VALUES(:product, :price, :stock)"),
                          {"product":user_product , "price":user_price , "stock":user_stock})

with engine.connect() as connection:
     result=connection.execute(text("SELECT * FROM products"))
     for row in result:
         print(row)

