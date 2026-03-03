from flask import Flask, render_template, request, redirect, url_for, session
import requests

app = Flask(__name__)
app.secret_key = "supersecretkey"

# Dummy login credentials
USERNAME = "admin"
PASSWORD = "1234"


@app.route('/', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        if username == USERNAME and password == PASSWORD:
            session['user'] = username
            return redirect(url_for('home'))
        else:
            error = "Invalid Username or Password"

    return render_template("login.html", error=error)


@app.route('/home', methods=['GET', 'POST'])
def home():
    if 'user' not in session:
        return redirect(url_for('login'))

    status = None
    url = None

    if request.method == 'POST':
        url = request.form['url']

        if not url.startswith("http"):
            url = "https://" + url

        try:
            response = requests.get(url, timeout=5)
            if response.status_code == 200:
                status = "Online"
            else:
                status = "Offline"
        except:
            status = "Offline"

    return render_template("index.html", status=status, url=url)


@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))


if __name__ == '__main__':
    app.run()