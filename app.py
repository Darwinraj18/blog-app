from flask import Flask
from flask_restful import Api
from config import Config
from database import db
from model.userModel import User
from model import blogModel
from controller.userController import userController
from controller.blogController import blogController


app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)

with app.app_context():
    db.create_all()  # tables will be created now

api = Api(app)

user_Controller = userController()

app.add_url_rule("/userRegistration", view_func=user_Controller.userRegistration, methods=["POST"])

app.add_url_rule(
    "/getUser/<int:id>",   # pass id in URL
    view_func=user_Controller.getUser,
    methods=["GET"]
)

app.add_url_rule("/updateUser/<int:id>",view_func=user_Controller.updateUser,methods=["PUT"])
app.add_url_rule("/deleteUser/<int:id>",view_func=user_Controller.deleteUser,methods=["DELETE"])


blog_controller = blogController()

# Add route for creating blogs
app.add_url_rule("/createBlog", view_func=blog_controller.createBlog, methods=["POST"])
app.add_url_rule("/getBlog/<int:user_id>", view_func=blog_controller.getBlog, methods=["GET"])
app.add_url_rule("/updateBlog/<int:id>", view_func=blog_controller.updateBlog, methods=["PUT"])
app.add_url_rule("/delteBlog/<int:id>",view_func=blog_controller.delteBlog,methods=['DELETE'])

if __name__ == "__main__":
    app.run(debug=True)