	# 데이터 검증 및 입출력

from pydantic import BaseModel

class ProductCreate(BaseModel):
    name: str
    price: int

class ProductUpdate(BaseModel):
    name: str | None = None
    price: int | None = None