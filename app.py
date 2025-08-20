from flask import Flask, render_template, request, redirect, url_for, session
import mysql.connector
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'clave_secreta_segura'

def get_db_connection():
    return mysql.connector.connect(
        host='127.0.0.1',
        user='root',
        password='', 
        database='noticiasdb'
    )

@app.route('/')
def index():
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    search = request.args.get('search')
    categoria = request.args.get('categoria')
    query = "SELECT * FROM noticias"
    filters = []
    if search:
        filters.append(f"titulo LIKE '%{search}%'")
    if categoria:
        filters.append(f"categoria = '{categoria}'")
    if filters:
        query += " WHERE " + " AND ".join(filters)
    cursor.execute(query)
    noticias = cursor.fetchall()
    conn.close()
    return render_template('index.html', noticias=noticias, es_admin=session.get('autorizado'))

@app.route('/register', methods=['GET', 'POST'])
def register():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM usuarios WHERE username = %s", (username,))
        existing_user = cursor.fetchone()
        if existing_user:
            conn.close()
            return "<h3>El usuario ya existe. Escoge otro nombre.</h3><a href='/register'>Volver al registro</a>"
        cursor = conn.cursor()
        cursor.execute("INSERT INTO usuarios (username, password, es_autorizado) VALUES (%s, %s, %s)", 
                       (username, password, False))
        conn.commit()
        conn.close()
        return redirect(url_for('login'))
    return render_template('register.html')

@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form['username']
        password = request.form['password']
        conn = get_db_connection()
        cursor = conn.cursor(dictionary=True)
        cursor.execute("SELECT * FROM usuarios WHERE username = %s", (username,))
        user = cursor.fetchone()
        conn.close()
        if user and user['password'] == password:
            session['user_id'] = user['id']
            session['username'] = user['username']
            session['autorizado'] = user['es_autorizado']
            return redirect(url_for('index'))
    return render_template('login.html')

@app.route('/login_admin', methods=['POST'])
def login_admin():
    admin_username = request.form['admin_username']
    admin_password = request.form['admin_password']
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM usuarios WHERE username = %s AND es_autorizado = TRUE", (admin_username,))
    admin = cursor.fetchone()
    conn.close()
    if admin and admin['password'] == admin_password:
        session['user_id'] = admin['id']
        session['username'] = admin['username']
        session['autorizado'] = admin['es_autorizado']
        return redirect(url_for('index'))
    return "<h3>Acceso denegado: No es administrador o datos incorrectos</h3> <a href='/login'>Volver</a>"

@app.route('/logout')
def logout():
    session.clear()
    return redirect(url_for('index'))

@app.route('/agregar', methods=['GET', 'POST'])
def agregar():
    if not session.get('autorizado'):
        return redirect(url_for('index'))
    if request.method == 'POST':
        titulo = request.form['titulo']
        contenido = request.form['contenido']
        categoria = request.form['categoria']
        fecha = datetime.now().date()
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute("INSERT INTO noticias (titulo, contenido, categoria, fecha_publicacion, usuario_id) VALUES (%s, %s, %s, %s, %s)",
                       (titulo, contenido, categoria, fecha, session['user_id']))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('agregar.html', es_admin=session.get('autorizado'))

@app.route('/editar/<int:noticia_id>', methods=['GET', 'POST'])
def editar_noticia(noticia_id):
    if not session.get('autorizado'):
        return redirect(url_for('index'))
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    if request.method == 'POST':
        titulo = request.form['titulo']
        contenido = request.form['contenido']
        categoria = request.form['categoria']
        cursor.execute("UPDATE noticias SET titulo=%s, contenido=%s, categoria=%s WHERE id=%s",
                       (titulo, contenido, categoria, noticia_id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    cursor.execute("SELECT * FROM noticias WHERE id = %s", (noticia_id,))
    noticia = cursor.fetchone()
    conn.close()
    return render_template('editar.html', noticia=noticia, es_admin=session.get('autorizado'))

@app.route('/eliminar/<int:noticia_id>', methods=['POST'])
def eliminar_noticia(noticia_id):
    if not session.get('autorizado'):
        return redirect(url_for('index'))
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM noticias WHERE id = %s", (noticia_id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

@app.route('/noticia/<int:noticia_id>', methods=['GET', 'POST'])
def noticia(noticia_id):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    if request.method == 'POST' and 'user_id' in session:
        contenido = request.form['contenido']
        cursor.execute("INSERT INTO comentarios (noticia_id, contenido, usuario_id) VALUES (%s, %s, %s)", 
                       (noticia_id, contenido, session['user_id']))
        conn.commit()
    cursor.execute("SELECT * FROM noticias WHERE id = %s", (noticia_id,))
    noticia = cursor.fetchone()
    cursor.execute("SELECT c.contenido, u.username FROM comentarios c JOIN usuarios u ON c.usuario_id = u.id WHERE noticia_id = %s", (noticia_id,))
    comentarios = cursor.fetchall()
    conn.close()
    return render_template('noticia.html', noticia=noticia, comentarios=comentarios, es_admin=session.get('autorizado'))

if __name__ == '__main__':
    app.run(debug=True)
