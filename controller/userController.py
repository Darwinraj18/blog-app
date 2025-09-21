# controller/userController.py
from flask import request,jsonify
from database import db
from model.userModel import User

class userController:

    def userRegistration(self):
        user_data = request.get_json() or request.form
        if not user_data:
            return {"error": "Data not found"}, 400
        
        user = User(
            name=user_data.get("name"),
            email=user_data.get("email"),
            phone=user_data.get("phone")
        )
        db.session.add(user)
        db.session.commit()
        return {"message": "User created", "id": user.id}, 201
    

    def getUser(self,id):
        
        user = User.query.get(id)
        if not user:
            return{"error":"user not found"},404
        
        return jsonify({
            "id":user.id,
            "name":user.name,
            "email":user.email,
            "phone":user.phone
        })
    

    def updateUser(self,id):
        data = request.json
        user = User.query.get(id)

        if not user:
            return{"error":"User not found"},404
            
        user.name = data.get("name",user.name)
        user.email= data.get("email",user.email)
        user.phone =data.get("phone",user.phone)
        db.session.commit()
        return{"message":"Updated","id":user.id}
    

    def deleteUser(self,id):

        user_id = User.query.get(id)

        if not user_id:
             return{"error":"User not found"},404
        
        db.session.delete(user_id)
        db.session.commit()
        return{"error":"User delteted","id":user_id},200
    
    
