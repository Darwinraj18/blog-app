
from flask import request,jsonify
from database import db
from model.blogModel import Blog


class blogController:
    
    # CREATE BLOG
    def createBlog(self):
        data = request.json
        if not data:
            return{"error":"Data not found"},404
        
        blog = Blog(
            user_id = data.get("user_id"),
            blog_title = data.get("blog_title"),
            blog_content = data.get("blog_content")
        )
        db.session.add(blog)
        db.session.commit()
        return {"message": "Blog created", "id": blog.blog_id}, 201

    # GET BLOG USING [USER ID] 
    def getBlog(self,user_id):
        blogs = Blog.query.filter_by(user_id=user_id).all()

        if not blogs:
            return{"error":"Blog Not found"}
        
        return jsonify([
            {
            "user_id":blog.user_id,
            "blog_title":blog.blog_title,
            "blog_content":blog.blog_content
        }
        for blog in blogs
        ])
         
    
    
    # UPDATE BLOG USING BLOG ID
    def updateBlog(self,id):
        data = request.json
        blog = Blog.query.get(id)

        if not blog:
            return{"error":"blog not found"},404
        
        blog.blog_title = data.get("blog_title",blog.blog_title)
        blog.blog_content = data.get("blog_content",blog.blog_content)
        db.session.commit()
        return{"error":"Update","id":blog.blog_id,"title":blog.blog_title,"content":blog.blog_content}

    # DELETE BLOG USING [BLOG ID]
    def delteBlog(self,id):
        blog_id = Blog.query.get(id)

        if not blog_id:
            return{"error":"Blog not found"},404
        
        db.session.delete(blog_id)
        db.session.commit()

        return{"error":"Blog deleted"},200
    
