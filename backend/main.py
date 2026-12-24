	# FastAPI 실행 및 API

# uvicorn main:app --reload
# http://127.0.0.1:8000

from fastapi import FastAPI, Depends, HTTPException, status
from database import engine, Base, SessionLocal
from sqlalchemy.orm import Session
import models
from schemas import ProductCreate, ProductUpdate

app = FastAPI()

Base.metadata.create_all(bind=engine)

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.post("/products")
def create_product(
    new_product: ProductCreate,
    db: Session = Depends(get_db)
):
    gizon_product = models.Product(name = new_product.name, price = new_product.price)

    db.add(gizon_product)
    db.commit()
    db.refresh(gizon_product)

    return gizon_product

@app.get("/products")
def all_products_get(db: Session = Depends(get_db)):
    
    result = db.query(models.Product).all()

    return result

@app.get("/products/{product_id}")
def only_one_get(product_id: int, db: Session = Depends(get_db)):
	result = db.get(models.Product, product_id)

	if not result:
		raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="조회하신 번호의 상품을 찾지 못했습니다."
		)
	return {"조회하신 상품: ": result}

@app.put("/products/{product_id}")
def put_need_all_input(
    product_id: int,
    new_product: ProductCreate,
    db: Session = Depends(get_db)
):
    existing_product = db.get(models.Product, product_id)

    if not existing_product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="조회하신 번호의 상품을 찾지 못했습니다."
        )

    existing_product.name = new_product.name
    existing_product.price = new_product.price

    db.commit()
    db.refresh(existing_product)

    return {"조회하신 상품: ": existing_product}

@app.delete("/products/{product_id}")
def delete_one_product(product_id: int, db: Session = Depends(get_db)):
	existing_product = db.get(models.Product, product_id)
	if not existing_product:
		raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="조회하신 번호의 상품을 찾지 못했습니다."
		)
	db.delete(existing_product) 
	db.commit()
	return {"message": "상품이 삭제되었습니다."}

@app.patch("/products/{product_id}")
def bubun_patch(
    product_id: int,
    new_product: ProductUpdate,
    db: Session = Depends(get_db)
):
    gizon_product = db.get(models.Product, product_id)

    if not gizon_product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="조회하신 번호의 상품을 찾지 못했습니다."
        )

    update_data = new_product.model_dump(exclude_unset=True)

    for key, value in update_data.items():
        setattr(gizon_product, key, value)

    db.commit()
    db.refresh(gizon_product)

    return {"message": "상품 수정 완료", "product": gizon_product}
