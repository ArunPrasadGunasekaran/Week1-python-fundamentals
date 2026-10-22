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
     price:float =Field(ge=0, description="The price must be greater than zero")


@app.patch("/update_product", status_code=status.HTTP_200_OK)
def patch_newproduct(item: Item):
    new_item = item.model_dump()
    with engine.begin() as connection:
        result = connection.execute(
            text("""
                     UPDATE products
                     SET price = :price
                     WHERE product_id = :product_id
                     RETURNING product_id, product_name, price, stock, is_active
                      """),
            {
                "price": new_item["price"],
                "product_id": new_item["product_id"]
            }
        )
        new_product = result.fetchone()
        if new_product:
            return dict(new_product._mapping)
        else:
            return "Not Found"







