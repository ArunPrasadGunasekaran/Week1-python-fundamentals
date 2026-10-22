from http.client import HTTPException
from fastapi import FastAPI , status , Query
from sqlalchemy import text , create_engine
from sqlalchemy.exc import SQLAlchemyError
from dotenv import load_dotenv
import os

from streamlit import logger

load_dotenv()
get_url=os.getenv("URL")
engine=create_engine(get_url)
app=FastAPI()

@app.get("/Pagination",status_code=status.HTTP_200_OK)
def get_productbyID(
        row_count:int = Query(default=10, gt=0),
        offset_count:int=Query(default=0, ge=0)
        ):
    try:
        with engine.begin() as connection:
            result=  connection.execute(
            text("""
        SELECT product_id, product_name, price, stock, is_active
        FROM products 
        LIMIT :row OFFSET :offset 
        """),
        {
                "row": row_count,
                "offset": offset_count
                })
        product=result.mappings().all()
        products=[]
        for row in product:
          eachrow=dict(row)
          products.append(eachrow)
        return products

    except SQLAlchemyError:
        logger.exception("Database error while retrieving products")
        raise HTTPException(
                    status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
                    detail= "unable to retrieve products data to a database error"

        )





