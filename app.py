from flask import Flask
from uuid import UUID
app=Flask(__name__)


@app.route("/")
def home():
    return("Home Page")

@app.route("/about")
def about():
    return("About Page")

@app.route("/contact")
def contact():
    return("Contact Page")


# Dynamic Routes
@app.route("/user/<name>")
def users(name):
    return f"Hello {name}"

# Multiple Dynamic parameters 
@app.route("/student/<name>/<course>")
def student(name, course):
    return f"Hello {name}, you are enrolled into this {course}"

# URL converter 
# Interger converter
@app.route("user/<int: id>")
def user(id):
    return f"User Id : {id}"

#String converter 
@app.route("/user/<string:name>")
def users(name):
    return f"Hello {name}"

#Float converter 
@app.route("/product/<float:price>")
def product(price):
    return f"Product Price: {price}"

# Path Converter
@app.route("/files/<path:file_path>")
def files(file_path):
    return file_path

#UUID Converter
@app.routes("student/uuid:user_id")
def uuid(user_id):
    return str(user_id)


if __name__ =="__main__":
    app.run(debug=True)