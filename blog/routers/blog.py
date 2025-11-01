from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from typing import List
from .. import models, schemas
from ..database import get_db
from ..repository import blog 
from ..oauth2 import get_current_user

router = APIRouter(
    tags=['blogs'],
    prefix="/blog"
)


@router.get("/", response_model=List[schemas.ShowBlog]) 
def all(db: Session = Depends(get_db), current_user: schemas.User = Depends(get_current_user)):
    # blogs = db.query(models.Blog).all() 
    # return blogs  
    # these two lines are moved to repository/blog.py
    return blog.get_all(db)


@router.post("/", status_code=status.HTTP_201_CREATED) # specify 201 status code for creation 
def create(request: schemas.Blog, db: Session = Depends(get_db), current_user: schemas.User = Depends(get_current_user)): # <-- db session injected 
    # the following lines are moved to repository/blog.py
    return blog.create_blog(db, request)

@router.get("/{id}", response_model=schemas.ShowBlog) 
def show(id: int, db: Session = Depends(get_db), current_user: schemas.User = Depends(get_current_user)):
    blog = db.query(models.Blog).filter(models.Blog.id == id).first() # fetch blog by id 
    if not blog: 
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {'detail': f'Blog with id {id} not found'} 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail=f'Blog with id {id} not found') 
    return blog 

@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT) 
def delete(id: int, db: Session = Depends(get_db), current_user: schemas.User = Depends(get_current_user)): 
    blog = db.query(models.Blog).filter(models.Blog.id == id) 
    if not blog.first(): 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail=f'Blog with id {id} not found') 
    blog.delete(synchronize_session=False) 
    db.commit() 
    return {'data':{'blog': f'Blog with id {id} deleted successfully!'}} 

@router.put("/{id}", status_code=status.HTTP_202_ACCEPTED, tags=['blogs']) 
def update(id: int, request: schemas.Blog, db: Session = Depends(get_db), current_user: schemas.User = Depends(get_current_user)): 
    blog = db.query(models.Blog).filter(models.Blog.id == id) 
    if not blog.first(): 
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
                            detail=f'Blog with id {id} not found') 
    blog.update({'title': request.title, 'body': request.body}) 
    db.commit() 
    return 'updated successfully'