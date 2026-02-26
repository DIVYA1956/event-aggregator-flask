from flask import Flask, render_template, request, redirect, url_for, session
from pymongo import MongoClient

app = Flask(__name__)
app.secret_key = "supersecretkey"   # Needed for session

# ---------------- MongoDB Connection ----------------
client = MongoClient("mongodb://localhost:27017/")
db = client["student_database"]
collection = db["students"]

# ---------------- HOME ----------------
@app.route('/')
def home():
    return render_template('index.html')

# ---------------- SIGNUP ----------------
@app.route('/signup')
def signup():
    return render_template('student_signup.html')

@app.route('/student_signup', methods=['POST'])
def student_signup():
    student_data = {
        "student_id": request.form['student_id'],
        "student_name": request.form['student_name'],
        "student_email": request.form['student_email'],
        "password": request.form['password'],
        "department": request.form['department'],
        "year": request.form['year'],
        "skills": request.form['skills'],
        "interest": request.form['interest']
    }

    collection.insert_one(student_data)
    return redirect(url_for('login'))

# ---------------- LOGIN ----------------
@app.route('/login')
def login():
    return render_template('login.html')

@app.route('/login_check', methods=['POST'])
def login_check():
    name = request.form['name']
    password = request.form['password']

    user = collection.find_one({
        "student_name": name,
        "password": password
    })

    if user:
        session["user"] = name   # STORE SESSION
        return redirect(url_for('dashboard'))
    else:
        return "Invalid credentials. Please signup first."

# ---------------- DASHBOARD ----------------
@app.route('/dashboard')
def dashboard():
    if "user" not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html')

@app.route('/profile')
def profile():
    if "user" not in session:
        return redirect(url_for('login'))
    return render_template('profile.html', user=session["user"])

# ---------------- Protected Event Pages ----------------
# Hackathon Page
@app.route("/hackathon")
def hackathon():
    return render_template("hackathon.html")

@app.route('/sih')
def sih():
    return render_template('sih.html')

@app.route('/hackwithinfy')
def hackwithinfy():
    return render_template('hackwithinfy.html')

@app.route('/intern')
def intern():
    return render_template('intern.html')

@app.route('/infosys')
def infosys():
    return render_template('infosys.html')

@app.route('/microsoft')
def microsoft():
    return render_template('microsoft.html')

@app.route('/seminar')
def seminar():
    return render_template('seminar.html')


@app.route('/gdg')
def gdg():
    return render_template('gdg.html')


@app.route('/msr')
def msr():
    return render_template('msr.html')


@app.route('/ncs')
def ncs():
    return render_template('ncs.html')

@app.route('/awsc')
def awsc():
    return render_template('awsc.html')

# ---------------- LOGOUT ----------------
@app.route('/logout')
def logout():
    session.pop("user", None)
    return redirect(url_for('home'))

# ---------------- RUN ----------------
if __name__ == '__main__':
    app.run(debug=True)