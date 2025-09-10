import sqlite3
from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)
DB_NAME = "perpus.db"

def connectdb():
    conn = sqlite3.connect(DB_NAME)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = connectdb()
    conn.execute('''CREATE TABLE IF NOT EXISTS peminjaman (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    namaProduk VARCHAR(100)NOT NULL,
                    harga VARCHAR(100) NOT NULL,
                    stok VARCHAR(100)NOT NULL,
                    deskripsi VARCHAR(100)NOT NULL
                 )
                ''')
    conn.commit()
    conn.commit()

@app.route('/')
def index():
    conn = connectdb()
    peminjam = conn.execute("SELECT * FROM peminjaman").fetchall()
    conn.close()
    return render_template('index.html', peminjaman=peminjam)

@app.route('/add', methods=['GET','POST'])
def add():
    if request.method == 'POST':
        namaProduk = request.form['namaProduk']
        harga = request.form['harga']
        stok = request.form['stok']
        deskripsi = request.form['deskripsi']
        conn = connectdb()
        conn.execute("INSERT INTO peminjaman (namaProduk, harga, stok, deskripsi) VALUES (?,?, ?, ?)", (namaProduk, harga, stok, deskripsi))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    conn = connectdb()
    peminjam = conn.execute('SELECT * FROM peminjaman WHERE id = ?', (id,)).fetchone()
    if not peminjam:
        return "produk tidak ditemukan", 404
    
    if request.method == 'POST':
        namaProduk = request.form['namaProduk']
        harga = request.form['harga']
        stok = request.form['stok']
        deskripsi = request.form['deskripsi']
        conn.execute('UPDATE peminjaman SET namaProduk = ?, harga = ?, stok = ?, deskripsi = ? WHERE id = ?', (namaProduk, harga, stok, deskripsi, id))
        conn.commit()
        conn.close()
        return redirect(url_for('index'))
    
    conn.close()
    return render_template('edit.html', peminjam=peminjam)

@app.route('/delete/<int:id>')
def delete(id):
    conn = connectdb()
    conn.execute('DELETE FROM peminjaman WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    return redirect(url_for('index'))

if __name__ == '__main__':
    init_db()
    app.run(debug=True)