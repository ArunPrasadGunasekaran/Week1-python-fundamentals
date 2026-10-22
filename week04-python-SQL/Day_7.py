from sqlalchemy import create_engine , text
from dotenv import load_dotenv
import os
load_dotenv()

db_url=os.getenv("URL")
user_Product_ID=int(input("Enter product ID:"))

engine = create_engine(db_url)

with engine.begin() as connection:
    result=connection.execute(
        text( """
        DELETE FROM products
        WHERE product_id = :product_id
        """),
    {
        "product_id" : user_Product_ID
    }
    )
    count=result.rowcount
    if count>0:
        print("Product updated successfully")
    else :
        print("Product not updated")



with engine.connect() as connection:
     result=connection.execute(text("SELECT * FROM products"))

     for row in result:
         print(row)

