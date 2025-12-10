from flask import Flask, request, jsonify
import os
import psycopg2
from psycopg2.extras import RealDictCursor
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)

DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:postgres@db:5432/employees")

def get_conn():
    return psycopg2.connect(DATABASE_URL, cursor_factory=RealDictCursor)

@app.route('/health')
def health():
    return jsonify({'status':'ok'})

@app.route('/employees', methods=['GET'])
def list_employees():
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT id, name, email, department, salary FROM employees ORDER BY id;")
    rows = cur.fetchall()
    cur.close(); conn.close()
    return jsonify(rows)

@app.route('/employees/<int:eid>', methods=['GET'])
def get_employee(eid):
    conn = get_conn(); cur = conn.cursor()
    cur.execute("SELECT id, name, email, department, salary FROM employees WHERE id=%s", (eid,))
    row = cur.fetchone()
    cur.close(); conn.close()
    if not row:
        return jsonify({'error':'not found'}), 404
    return jsonify(row)

@app.route('/employees', methods=['POST'])
def create_employee():
    data = request.json
    name = data.get('name'); email = data.get('email'); dept = data.get('department'); salary = data.get('salary')
    conn = get_conn(); cur = conn.cursor()
    cur.execute("""INSERT INTO employees (name, email, department, salary)
                   VALUES (%s,%s,%s,%s) RETURNING id""", (name,email,dept,salary))
    new_id = cur.fetchone()['id']
    conn.commit(); cur.close(); conn.close()
    return jsonify({'id': new_id, 'name':name, 'email':email, 'department':dept, 'salary':salary}), 201

@app.route('/employees/<int:eid>', methods=['PUT'])
def update_employee(eid):
    data = request.json
    conn = get_conn(); cur = conn.cursor()
    cur.execute("""UPDATE employees SET name=%s, email=%s, department=%s, salary=%s WHERE id=%s RETURNING id""", 
                (data.get('name'), data.get('email'), data.get('department'), data.get('salary'), eid))
    res = cur.fetchone()
    if not res:
        cur.close(); conn.close()
        return jsonify({'error':'not found'}), 404
    conn.commit(); cur.close(); conn.close()
    return jsonify({'id': eid})

@app.route('/employees/<int:eid>', methods=['DELETE'])
def delete_employee(eid):
    conn = get_conn(); cur = conn.cursor()
    cur.execute('DELETE FROM employees WHERE id=%s RETURNING id', (eid,))
    res = cur.fetchone()
    if not res:
        cur.close(); conn.close()
        return jsonify({'error':'not found'}), 404
    conn.commit(); cur.close(); conn.close()
    return jsonify({'id': eid})
