from flask import Flask, render_template, request, redirect, url_for
import os, requests
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)
BACKEND_URL = os.getenv('BACKEND_URL', 'http://backend:5000')

@app.route('/')
def index():
    try:
        r = requests.get(f"{BACKEND_URL}/employees", timeout=3)
        employees = r.json()
    except Exception as e:
        employees = []
    return render_template('index.html', employees=employees)

@app.route('/create', methods=['POST'])
def create():
    data = {
        'name': request.form['name'],
        'email': request.form['email'],
        'department': request.form['department'],
        'salary': request.form['salary']
    }
    requests.post(f"{BACKEND_URL}/employees", json=data, timeout=3)
    return redirect(url_for('index'))

@app.route('/delete/<int:eid>')
def delete(eid):
    requests.delete(f"{BACKEND_URL}/employees/{eid}", timeout=3)
    return redirect(url_for('index'))
