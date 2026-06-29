from flask import Flask, render_template
from flask_scss import Scss
from flask_sqlalchemy import SQLAlchemy

# Initialize the Flask application
app = Flask(__name__)

# Define the route (the URL path) for the homepage
@app.route('/')
def home():
    return render_template("index.html")

# Run the app if this file is executed directly
if __name__ == '__main__':
    app.run(debug=True)