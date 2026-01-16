from datetime import timedelta
from flask import Flask, render_template, request, redirect, url_for, abort, Response, session
import sys

app = Flask(__name__)

# @app.route('/hello')
# def func():
#     name = request.args.get('name', "Flask")
#     return f"Hello {name}"
#     # return f"<h1>this is a cute function.</h1>"

# redirects and aborts
# @app.route('/')
# def hi():
#     return "hi"

# @app.route("/login")
# def login():
#     return redirect(url_for("site"))

# @app.route('/site2')
# def site():
#     # return "This is redirected from /login"
#     abort(401)

# Showing error messages
# @app.route('/')
# @app.errorhandler(404)
# def hello():
#     return "Invalid Location", 404

# d = {"key" : "value"}

# @app.route('/')
# def hi():
#     return Response("hello")

# with app.test_client() as client:
#     response = client.get("/")
#     print(response.status_code)
#     print(response.mimetype)

app.secret_key = b'_5#y2L"F4Q8z\n\xec]/'
app.permanent_session_lifetime = timedelta(days = 365)

@app.route('/')
def start():
    if 'username' in session:
        return "You got logged in"
    return "You are not logged in"

@app.route('/login', methods=["GET", "POST"])
def login():
    if request.method == "POST":
        session['username'] = request.form['username']
        session.permanent = True
        return redirect(url_for('start'))

    return '''
    <form method = POST>
        <p><input type=text name = username></p>
        <p><input type=submit value = login></p>
    </form>
    '''