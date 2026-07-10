from flask import Flask, render_template
from flask_scss import Scss
from flask_sqlalchemy import SQLAlchemy
#built into python to find the exact time
from datetime import datetime, timezone
#for google sing-in
from authlib.integrations.flask_client import OAuth
#connecting with google sign-in
from flask import url_for, session, redirect

# Initialize the Flask application
app = Flask(__name__)

# Configure database file location
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

# Secret key for securing browser sessions
app.secret_key = 'super-secret-random-key-change-this-later'

# Google OAuth Credentials
app.config['GOOGLE_CLIENT_ID'] = '535801928009-tmv5nu82jn6u6fh4uuph1cfiddcspmln.apps.googleusercontent.com'
app.config['GOOGLE_CLIENT_SECRET'] = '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'

# Initialize the database with Flask app
db = SQLAlchemy(app)

oauth = OAuth(app)
google = oauth.register(
    name='google',
    client_id=app.config['GOOGLE_CLIENT_ID'],
    client_secret=app.config['GOOGLE_CLIENT_SECRET'],
    server_metadata_url='https://accounts.google.com/.well-known/openid-configuration',
    client_kwargs={
        'scope': 'openid email profile'
    }
)

# Define the route (the URL path) for the homepage
@app.route('/')
def home():
    return render_template("index.html")

#define the route for the questions page
@app.route('/questions')
def questions():
        return render_template("questions.html")

#creating a user table in database
class User(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    # To identify them via Google
    google_id = db.Column(db.String(100), unique=True)
    current_streak = db.Column(db.Integer, default=0)
    # Stores just the date part
    last_completion_date = db.Column(db.Date, nullable=True) 


#this gets the current data and time in UTC
current_utc_time = datetime.now(timezone.utc)

#if you just need the date part (Year-Month-Day) to compare days:
current_utc_date = current_utc_time.date()

#starting the redirection to sign in with google and bring user back
from flask import url_for, session, redirect

# Route 1: Directs the user to Google's sign-in page
@app.route('/login')
def login():
    redirect_uri = url_for('auth', _external=True)
    return google.authorize_redirect(redirect_uri)

# Route 2: Where Google sends the user back after successful login
@app.route('/login/callback')
def auth():
    token = google.authorize_access_token()
    user_info = token.get('userinfo')
    if user_info:
        # Save their unique Google ID inside the browser session
        session['user_id'] = user_info['sub']
        session['user_name'] = user_info['name']
    return redirect('/')

# Route 3: Logs the user out by clearing their session data
@app.route('/logout')
def logout():
    session.clear()
    return redirect('/')

#always have to be at the end of the file
# Run the app if this file is executed directly
if __name__ == '__main__':
    app.run(debug=True)