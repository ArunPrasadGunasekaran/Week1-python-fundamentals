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
     price:float =Field(gt=0, description="The price must be greater than zero")
     stock:int=Field(ge=0, description="The stock must be greater than zero")


# @app.post("/newproduct",status_code=status.HTTP_201_CREATED)
# def Post_newproduct(item:Item):
#     new_item=item.model_dump()
#     print(new_item)
#     with engine.begin() as connection:
#        result= connection.execute(
#         text("""
#             INSERT INTO products (product_name, price, stock)
#             VALUES(:product_name, :price, :stock)
#             RETURNING product_id, product_name, price, stock, is_active
#              """),
#         {
#                   "product_name": new_item["product_name"],
#                   "price": new_item["price"],
#                   "stock":new_item["stock"]
#         }
#        )
#        new_product = result.fetchone()
#        print(
#              f"new product is added successfully . "
#              f"ProductName: {new_product.product_name}, "
#              f"Product_id{new_product.product_id}"
#         )
#        return dict(new_product._mapping)
#
#    # AllProducts=connection.execute(text("SELECT *FROM products"))
#    # for row in AllProducts:
#    # print(row)


#put


@app.put("/newproduct",status_code=status.HTTP_200_OK)
def put_newproduct(item:Item):
     new_item=item.model_dump()
     print(new_item)
     with engine.begin() as connection:
       result= connection.execute(
         text("""
             UPDATE products
             SET(product_name= :product_name, 
             price= :price, 
             stock= :stock)
             WHERE product_id = :product_id
             RETURNING product_id, product_name, price, stock, is_active
              """),
          {
                   "product_name": new_item["product_name"],
                   "price": new_item["price"],
                   "stock":new_item["stock"],
                   "product_id": new_item["product_id"]
         }
        )
       new_product = result.fetchone()
       print(
              f"new product is added successfully . "
              f"ProductName: {new_product.product_name}, "
              f"Product_id{new_product.product_id}"
         )
       return dict(new_product._mapping)





