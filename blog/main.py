from fastapi import FastAPI
from . import models, database
from .routers import blog, user, authentication

# Initialize FastAPI app 
app = FastAPI() 

# Create the database tables 
models.Base.metadata.create_all(bind = database.engine) 

# Connection to the database and session management 
# def get_db(): 
#     db = database.SessionLocal() 
#     try: 
#         yield db 
#     finally: 
#         db.close() 
# this is now moved to database.py

# Create a new blog entry 
# @app.post("/blog", status_code=status.HTTP_201_CREATED, tags=['blogs']) # specify 201 status code for creation 
# def create(request: schemas.Blog, db: Session = Depends(get_db)): # <-- db session injected 
#     new_blog = models.Blog(title=request.title, body=request.body, user_id = 2) # create new blog instance 
#     db.add(new_blog) 
#     db.commit() 
#     db.refresh(new_blog) 
#     return new_blog 

# @app.get("/blog", response_model=List[schemas.ShowBlog], tags=['blogs']) 
# def all(db: Session = Depends(get_db)): 
#     blogs = db.query(models.Blog).all() 
#     return blogs 
# better way:

# @app.get("/blog/{id}", response_model=schemas.ShowBlog, tags=['blogs']) 
# def show(id: int, db: Session = Depends(get_db), response: Response = None, status_code=status.HTTP_200_OK):
#     blog = db.query(models.Blog).filter(models.Blog.id == id).first() # fetch blog by id 
#     if not blog: 
#         # response.status_code = status.HTTP_404_NOT_FOUND
#         # return {'detail': f'Blog with id {id} not found'} 
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
#                             detail=f'Blog with id {id} not found') 
#     return blog 

# @app.delete("/blog/{id}", status_code=status.HTTP_204_NO_CONTENT, tags=['blogs']) 
# def delete(id: int, db: Session = Depends(get_db)): 
#     blog = db.query(models.Blog).filter(models.Blog.id == id) 
#     if not blog.first(): 
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
#                             detail=f'Blog with id {id} not found') 
#     blog.delete(synchronize_session=False) 
#     db.commit() 
#     return {'data':{'blog': f'Blog with id {id} deleted successfully!'}} 

# @app.put("/blog/{id}", status_code=status.HTTP_202_ACCEPTED, tags=['blogs']) 
# def update(id: int, request: schemas.Blog, db: Session = Depends(get_db)): 
#     blog = db.query(models.Blog).filter(models.Blog.id == id) 
#     if not blog.first(): 
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, 
#                             detail=f'Blog with id {id} not found') 
#     blog.update({'title': request.title, 'body': request.body}) 
#     db.commit() 
#     return 'updated successfully'
# better way: all this is moved to routers/blog.py
app.include_router(blog.router)


# @app.post("/user", response_model=schemas.ShowUser, status_code=status.HTTP_201_CREATED, tags=['users'])
# def create_user(request: schemas.User, db : Session=Depends(get_db)):
#     hashed_password = pwd_context.hash(request.password)
#     new_user = models.User(name = request.name, email=request.email, password=hashed_password)
#     db.add(new_user)
#     db.commit()
#     db.refresh(new_user)
#     return new_user

# @app.get("/user/{id}", response_model=schemas.ShowUser, tags=['users'])
# def get_user(id: int, db: Session=Depends(get_db)):
#     user = db.query(models.User).filter(models.User.id == id).first()
#     if not user:
#         raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
#                             detail=f'User with id {id} not found')
#     return user
# better way: all this is moved to routers/user.py
app.include_router(user.router)

# Now the main.py is clean and only includes the app initialization and router inclusion

app.include_router(authentication.router)