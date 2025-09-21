from app import create_app, db
from model.userModel import User
from model.blogModel import Blog

app = create_app()

with app.app_context():
    db.create_all()
    print("Tables created!")
