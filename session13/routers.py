#tao cac api
from fastapi import  FastAPI, Depends,APIRouter,HTTPException
from sqlalchemy.orm import Session
from database import get_db
from services import get_all_products, get_detail_product, post_add_product
from models import CreateProduct

router = APIRouter(
    prefix="/products",
    tags=["Product"]
)

# Viet API lay tat ca san pham

@router.get("/")
def get_products(db: Session = Depends(get_db)):
    return {
        "message": "lay danh sach san pham thanh cong",
        "data" : get_all_products(db)
    }

@router.get("/{product_id}")
def detail_product(product_id: int, db: Session = Depends(get_db)):
    product = get_detail_product(product_id, db)
    if product is None:
        raise HTTPException(
            status_code=404,
            detail={
                "message": "lay danh sach san pham khong thanh cong",
                "data" : product
            }
        )
    
    return {
        "message": "lay danh sach san pham thanh cong",
        "data" : product
    }

@router.post("/")
def add_product(product_in: CreateProduct, db: Session = Depends(get_db)):
   
    product = post_add_product(product_in, db)
    return {
        "message": "Them san pham thanh cong",
        "data": product
    }