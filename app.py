from flask import Flask, render_template, request, redirect, flash, session, url_for
from werkzeug.security import generate_password_hash, check_password_hash
import mysql.connector

app = Flask(__name__)
app.secret_key = 'minha_chave_secreta'

def get_db():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="",
        database="login_db"
    )

@app.route('/')
def home():
    return redirect(url_for('login'))
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']

        conn = get_db()
        cursor = conn.cursor()
        cursor.execute("SELECT password FROM usuarios WHERE username = %s", (username,))
        user = cursor.fetchone()
        cursor.close()
        conn.close()

        if user and check_password_hash(user[0], password):
            session['user'] = username
            return redirect(url_for('dashboard'))
        else:
            return 'Usuário ou senha incorretos'

    return render_template('login.html')

@app.route('/cadastrar', methods=['POST'])
def cadastrar():
    username = request.form['username']
    password = generate_password_hash(request.form['password'])

    conn = get_db()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO usuarios (username, password) VALUES (%s, %s)", (username, password))
        conn.commit()
        return 'Cadastro realizado com sucesso!'
    except:
        return 'Usuário já existe.'
    finally:
        cursor.close()
        conn.close()

@app.route('/dashboard')
def dashboard():
    if 'user' in session:
        return f'Bem-vindo, {session["user"]}!'
    return redirect(url_for('login'))

if __name__ == '__main__':
    app.run(debug=True)
