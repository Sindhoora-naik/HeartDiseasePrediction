from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# Home Login Page

@app.route("/")

def login():

    return render_template("login.html")

# Login Validation

@app.route("/login", methods=["POST"])

def validate():

    username = request.form["username"]

    password = request.form["password"]

    # Simple Login

    if username == "admin" and password == "admin123":

        return redirect("http://127.0.0.1:5000")

    else:

        return "Invalid Username or Password"

if __name__ == "__main__":

    app.run(port=4000, debug=True)