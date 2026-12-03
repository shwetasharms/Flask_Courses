from flask import Flask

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
def user(name):
    return f"Hello {name}"

# Multiple Dynamic parameters 
@app.route("/student/<name>/<course>")
def student(name, course):
    return f"Hello {name}, you are enrolled into this {course}"

if __name__ =="__main__":
    app.run(debug=True)