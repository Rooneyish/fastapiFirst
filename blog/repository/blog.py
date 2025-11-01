from sqlalchemy.orm import Session
from .. import models
from .. import schemas

# Repository functions for blog operations
def get_all(db: Session):
    blogs = db.query(models.Blog).all() 
    return blogs 

def create_blog(db: Session, request: schemas.Blog):
    new_blog = models.Blog(title=request.title, body=request.body, user_id = 2) # create new blog instance 
    db.add(new_blog) 
    db.commit() 
    db.refresh(new_blog) 
    return new_blog