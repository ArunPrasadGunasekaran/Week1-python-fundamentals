from fastapi import FastAPI , status
from fontTools.misc.cython import returns
from pydantic import BaseModel , Field
from sqlalchemy import text , create_engine
from dotenv import load_dotenv
import os
load_dotenv()
get_url=os.getenv("URL")
engine=create_engine(get_url)
app=FastAPI()

@app.get("/getProductBy/{product_id}",status_code=status.HTTP_200_OK)
def get_productbyID(product_id:int):
    with engine.begin() as connection:
       result=  connection.execute(
            text("""
                    SELECT product_id, product_name, price, stock, is_active
                    FROM products 
                    WHERE product_id = :product_id
        """),
{"product_id":product_id}
       )
       product=result.fetchone()
       print(product)
       return dict(product._mapping)




