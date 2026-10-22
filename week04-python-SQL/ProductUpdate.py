from fastapi import FastAPI ,status
from pydantic import BaseModel, Field
from sqlalchemy import text , create_engine

#for importing URL from.env
from dotenv import load_dotenv
import os
load_dotenv()
get_url=os.getenv("URL")
engine=create_engine(get_url)
#api
app=FastAPI()

class Item(BaseModel):
     product_id:int=Field(ge=0, description="Product_id can't be empty")
     product_name:str =Field(min_length=1,max_length=300,title="Product name can't be empty")
     price:float =Field(ge=0, description="The price must be greater than zero")
     stock:int=Field(ge=0, description="The stock must be greater than zero")

@app.put("/update_product", status_code=status.HTTP_200_OK)
def put_newproduct(item: Item):
    new_item = item.model_dump()
    print(new_item)
    with engine.begin() as connection:
        result = connection.execute(
            text("""
                     UPDATE products
                     SET product_name = :product_name, 
                     price = :price, 
                     stock = :stock
                     WHERE product_id = :product_id
                     RETURNING product_id, product_name, price, stock, is_active
                      """),
            {
                "product_name": new_item["product_name"],
                "price": new_item["price"],
                "stock": new_item["stock"],
                "product_id": new_item["product_id"]
            }
        )
        new_product = result.fetchone()
        if new_product:
            return dict(new_product._mapping)
        else:
            return "Not Found"







