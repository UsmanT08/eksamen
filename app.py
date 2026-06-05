from flask import Flask, render_template, request, jsonify, session, redirect
import mysql.connector

app = Flask(__name__)
app.secret_key = 'hemmelig123'

DB = {'host': 'localhost', 'database': 'bilutleie', 'user': 'root', 'password': 'Hei123'}

def db():
    try:
        return mysql.connector.connect(**DB)
    except:
        return None

@app.route('/')
def index():
    conn = db()
    biler = []
    if conn:
        cur = conn.cursor(dictionary=True)
        cur.execute("SELECT * FROM biler WHERE tilgjengelig = TRUE ORDER BY dagspris ASC")
        biler = cur.fetchall()
        conn.close()
    return render_template('index.html', biler=biler)

@app.route('/bil/<int:id>')
def bil(id):
    conn = db()
    if not conn:
        return redirect('/')
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT * FROM biler WHERE id = %s", (id,))
    bil = cur.fetchone()
    conn.close()
    return render_template('bil.html', bil=bil) if bil else redirect('/')

@app.route('/book', methods=['POST'])
def book():
    f = request.form
    conn = db()
    if not conn:
        return jsonify({'ok': False, 'melding': 'Databasefeil'})
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT id FROM bookinger WHERE bil_id=%s AND status!='kansellert'
        AND NOT (slutt_dato<=%s OR start_dato>=%s)
    """, (f['bil_id'], f['start_dato'], f['slutt_dato']))
    if cur.fetchone():
        conn.close()
        return jsonify({'ok': False, 'melding': 'Bilen er ikke ledig i denne perioden'})
    from datetime import datetime
    dager = (datetime.strptime(f['slutt_dato'], '%Y-%m-%d') - datetime.strptime(f['start_dato'], '%Y-%m-%d')).days
    if dager <= 0:
        return jsonify({'ok': False, 'melding': 'Ugyldig datoperiode'})
    cur.execute("SELECT dagspris FROM biler WHERE id=%s", (f['bil_id'],))
    pris = cur.fetchone()['dagspris'] * dager
    cur.execute("""
        INSERT INTO bookinger (bil_id, navn, epost, telefon, start_dato, slutt_dato, antall_dager, totalpris, status)
        VALUES (%s,%s,%s,%s,%s,%s,%s,%s,'bekreftet')
    """, (f['bil_id'], f['navn'], f['epost'], f['telefon'], f['start_dato'], f['slutt_dato'], dager, pris))
    conn.commit()
    booking_id = cur.lastrowid
    conn.close()
    return jsonify({'ok': True, 'booking_id': booking_id, 'dager': dager, 'pris': float(pris)})

@app.route('/mine-bookinger')
def mine_bookinger():
    return render_template('mine_bookinger.html')

@app.route('/api/mine')
def api_mine():
    epost = request.args.get('epost', '')
    conn = db()
    if not conn or not epost:
        return jsonify([])
    cur = conn.cursor(dictionary=True)
    cur.execute("""
        SELECT b.*, bi.merke, bi.modell FROM bookinger b
        JOIN biler bi ON b.bil_id=bi.id WHERE b.epost=%s ORDER BY b.opprettet DESC
    """, (epost,))
    res = cur.fetchall()
    conn.close()
    for r in res:
        r['start_dato'] = str(r['start_dato'])
        r['slutt_dato'] = str(r['slutt_dato'])
        r['opprettet'] = str(r['opprettet'])
        r['totalpris'] = float(r['totalpris'])
    return jsonify(res)

@app.route('/api/kanseller/<int:id>', methods=['POST'])
def kanseller(id):
    epost = request.json.get('epost')
    conn = db()
    if not conn:
        return jsonify({'ok': False})
    cur = conn.cursor()
    cur.execute("UPDATE bookinger SET status='kansellert' WHERE id=%s AND epost=%s AND start_dato>CURDATE()", (id, epost))
    conn.commit()
    ok = cur.rowcount > 0
    conn.close()
    return jsonify({'ok': ok})

@app.route('/admin')
def admin():
    if not session.get('admin'):
        return redirect('/admin/login')
    conn = db()
    cur = conn.cursor(dictionary=True)
    cur.execute("SELECT b.*, bi.merke, bi.modell FROM bookinger b JOIN biler bi ON b.bil_id=bi.id ORDER BY b.opprettet DESC LIMIT 50")
    bookinger = cur.fetchall()
    cur.execute("SELECT COUNT(*) as antall FROM bookinger WHERE status='bekreftet'")
    antall = cur.fetchone()['antall']
    cur.execute("SELECT COALESCE(SUM(totalpris),0) as sum FROM bookinger WHERE status='bekreftet'")
    inntekt = int(cur.fetchone()['sum'])
    conn.close()
    for b in bookinger:
        b['start_dato'] = str(b['start_dato'])
        b['slutt_dato'] = str(b['slutt_dato'])
        b['opprettet'] = str(b['opprettet'])
    return render_template('admin.html', bookinger=bookinger, antall=antall, inntekt=inntekt)

@app.route('/admin/login', methods=['GET', 'POST'])
def admin_login():
    feil = False
    if request.method == 'POST':
        if request.form.get('passord') == 'admin123':
            session['admin'] = True
            return redirect('/admin')
        feil = True
    return render_template('admin_login.html', feil=feil)

@app.route('/admin/logout')
def admin_logout():
    session.clear()
    return redirect('/')

if __name__ == '__main__':
    app.run(debug=True, port=5000)