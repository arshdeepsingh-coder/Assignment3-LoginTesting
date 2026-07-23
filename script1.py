from flask import Flask, render_template, request, redirect, url_for, session
from werkzeug.security import generate_password_hash, check_password_hash
import re

app = Flask(__name__)
app.secret_key = 'change_this_secret'

users = {
    'student@example.com': generate_password_hash('Password123')
}


@app.route('/', methods=['GET', 'POST'])
# Assignment 3: Black-box testing verification
def login():
    error = ''
    if request.method == 'POST':
        email = request.form['email']
        password = request.form['password']

        if not re.match(r'^[\w.-]+@[\w.-]+\.\w+$', email):
            error = 'Invalid email format.'
        elif password.strip() == '':
            error = 'Password cannot be empty.'
        elif email in users and check_password_hash(users[email], password):
            session['user'] = email
            return redirect(url_for('dashboard'))
        else:
            error = 'Invalid email or password.'
    return render_template('login.html', error=error)


@app.route('/dashboard')
def dashboard():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('dashboard.html', user=session['user'])


@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run(debug=True)

