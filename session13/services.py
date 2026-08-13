from models import Product, CreateProduct

def get_all_products(db):
    return db.query(Product).all()


def get_detail_product(product_id, db):
    return db.query(Product).filter(Product.id == product_id).first()


def post_add_product(product_in:CreateProduct, db):
    new_product = Product(
        name=product_in.name,
        price=product_in.price
    )
    
    db.add(new_product)
    db.commit()
    db.refresh(new_product)

    return new_product