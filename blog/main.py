# Import FastAPI framework and other required modules
from fastapi import FastAPI, Depends, status, Response, HTTPException
from . import models, schemas, database  # Import local modules for DB models, schemas, and DB connection
from sqlalchemy.orm import Session  # Import Session to handle DB sessions

# Initialize FastAPI app
app = FastAPI()

# Create the database tables based on models if they don't exist
models.Base.metadata.create_all(bind=database.engine)

# Function to get a database session for each request
def get_db():
    db = database.SessionLocal()  # Create a new session
    try:
        yield db  # Provide the session to route functions
    finally:
        db.close()  # Close the session after use

# -------------------- Blog CRUD Routes --------------------

# Route to create a new blog entry
@app.post("/blog", status_code=status.HTTP_201_CREATED)  # 201 = created
def create(request: schemas.Blog, db: Session = Depends(get_db)):
    """
    Create a new blog using data from request.
    - `request`: Blog data sent by client
    - `db`: SQLAlchemy session injected using Depends
    """
    new_blog = models.Blog(title=request.title, body=request.body)  # Create blog instance
    db.add(new_blog)  # Add to session
    db.commit()  # Commit transaction
    db.refresh(new_blog)  # Refresh instance to get updated DB values (like id)
    return new_blog  # Return newly created blog

# Route to get all blog entries
@app.get("/blog")
def all(db: Session = Depends(get_db)):
    """
    Fetch all blog entries from the database
    """
    blogs = db.query(models.Blog).all()  # Query all blogs
    return blogs

# Route to get a single blog by ID
@app.get("/blog/{id}")
def show(id: int, db: Session = Depends(get_db), response: Response = None, status_code=status.HTTP_200_OK):
    """
    Fetch a single blog by its ID
    - Raises 404 error if blog not found
    """
    blog = db.query(models.Blog).filter(models.Blog.id == id).first()  # Query blog by id
    if not blog:
        # Raise HTTP 404 Not Found if blog does not exist
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f'Blog with id {id} not found')
    return blog

# Route to delete a blog by ID
@app.delete("/blog/{id}", status_code=status.HTTP_204_NO_CONTENT)  # 204 = No Content
def delete(id: int, db: Session = Depends(get_db)):
    """
    Delete a blog by ID
    - Raises 404 error if blog not found
    """
    blog = db.query(models.Blog).filter(models.Blog.id == id)  # Query blog by id
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f'Blog with id {id} not found')
    blog.delete(synchronize_session=False)  # Delete the blog
    db.commit()  # Commit transaction
    return {'data': {'blog': f'Blog with id {id} deleted successfully!'}}

# Route to update a blog by ID
@app.put("/blog/{id}", status_code=status.HTTP_202_ACCEPTED)  # 202 = Accepted
def update(id: int, request: schemas.Blog, db: Session = Depends(get_db)):
    """
    Update a blog by ID with new title and body
    - Raises 404 error if blog not found
    """
    blog = db.query(models.Blog).filter(models.Blog.id == id)  # Query blog by id
    if not blog.first():
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail=f'Blog with id {id} not found')
    blog.update({'title': request.title, 'body': request.body})  # Update blog
    db.commit()  # Commit transaction
    return 'updated successfully'
