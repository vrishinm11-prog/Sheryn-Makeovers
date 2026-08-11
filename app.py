from flask import Flask, render_template, request, redirect, url_for, session

app = Flask(__name__)
app.secret_key = "your_secret_key"

# Demo credentials
USERNAME = "admin"
PASSWORD = "password123"

@app.route("/")
def home():
    #if "user" in session:
        #return render_template("home.html", username=session["user"])
    return render_template("home.html")
    
    #return redirect(url_for("login"))

@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        if username == USERNAME and password == PASSWORD:
            session["user"] = username
            return redirect(url_for("home"))
        else:
            error = "Invalid username or password."

    return render_template("login.html", error=error)

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))

@app.route("/register")
def register():
    return render_template("register.html")

@app.route("/booking history")
def booking_history():
    return render_template("booking history.html")

@app.route("/cancel")
def cancel():
    return render_template("cancel.html")

@app.route("/book")
def book():
    return render_template("book.html")

@app.route("/view")
def view():
    return render_template("view.html")

if __name__ == "__main__":
    app.run(debug=True)