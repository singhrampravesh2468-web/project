import os
from flask import Flask, render_template, url_for

base_dir = os.path.dirname(os.path.abspath(__file__))
app = Flask(
    __name__,
    template_folder=os.path.join(base_dir, '..', 'templates'),
    static_folder=os.path.join(base_dir, '..', 'static')
)

# @app.route("/")
# def login_page():
#     return render_template("login.html")

@app.route("/")
def home():
    return render_template("index.html")

@app.route("/about")
def about_us():
    return render_template("about.html")

@app.route("/products")
def products():
    return render_template("prod.html")

@app.route("/contact")
def contact_details():
    return render_template("cont.html")

if __name__ == '__main__':
    app.run(debug=True)
