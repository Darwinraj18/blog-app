from database import db
from datetime import datetime

class Blog(db.Model):
    blog_id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=False)
    blog_title = db.Column(db.String(200), nullable=False)
    blog_content = db.Column(db.String(1000), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
