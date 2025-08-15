from flask import Flask, request, session, redirect, render_template_string
import sqlite3
from werkzeug.security import check_password_hash

app = Flask(__name__)
app.secret_key = 'supersecretkey'

# HTML login form
login_page = '''
    <form method="POST">
        Username: <input type="text" name="username"><br><br>
        Password: <input type="password" name="password"><br><br>
        <input type="submit" value="Login">
    </form>
'''

# Function to get user from database
def get_user(username):
    conn = sqlite3.connect('users.db')
    cursor = conn.cursor()
    cursor.execute("SELECT username, password_hash FROM users WHERE username = ?", (username,))
    user = cursor.fetchone()
    conn.close()
    return user

# Route: Login page
@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        user = get_user(username)
        if user and check_password_hash(user[1], password):
            session['user'] = username
            return redirect('/dashboard')
        else:
            return "Invalid credentials!"
    return render_template_string(login_page)

# Route: Dashboard
@app.route('/dashboard')
def dashboard():
    if 'user' in session:
        return f"Welcome {session['user']}!"
    return redirect('/')

# Run the app
if __name__ == '__main__':
    app.run(debug=True)
