from flask import Flask, request, redirect, render_template_string, flash
import sqlite3, os
from pathlib import Path

app = Flask(__name__)
app.secret_key = os.environ.get('SECRET_KEY', 'dev-only-change-this')
DB_PATH = Path(__file__).with_name('erp.db')

def db():
    con = sqlite3.connect(DB_PATH)
    con.row_factory = sqlite3.Row
    con.execute('''CREATE TABLE IF NOT EXISTS students (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL, roll TEXT NOT NULL UNIQUE, branch TEXT NOT NULL,
        created_at TEXT DEFAULT CURRENT_TIMESTAMP)''')
    con.execute('''CREATE TABLE IF NOT EXISTS attendance (
        id INTEGER PRIMARY KEY AUTOINCREMENT, student_id INTEGER NOT NULL,
        status TEXT NOT NULL CHECK(status IN ('Present','Absent')),
        marked_on TEXT DEFAULT (date('now','localtime')),
        FOREIGN KEY(student_id) REFERENCES students(id))''')
    con.execute('''CREATE TABLE IF NOT EXISTS fees (
        id INTEGER PRIMARY KEY AUTOINCREMENT, student_id INTEGER NOT NULL,
        amount REAL NOT NULL CHECK(amount > 0), paid_on TEXT DEFAULT (date('now','localtime')),
        FOREIGN KEY(student_id) REFERENCES students(id))''')
    if con.execute('SELECT COUNT(*) FROM students').fetchone()[0] == 0:
        con.execute('INSERT INTO students(name,roll,branch) VALUES(?,?,?)',
                    ('Aarav Sharma','CSE001','Computer Science'))
        con.execute('INSERT INTO students(name,roll,branch) VALUES(?,?,?)',
                    ('Priya Verma','CSE002','Computer Science'))
        con.execute("INSERT INTO attendance(student_id,status) VALUES(1,'Present'),(1,'Present'),(1,'Absent'),(2,'Present')")
        con.execute('INSERT INTO fees(student_id,amount) VALUES(1,15000),(2,12000)')
    con.commit()
    return con

PAGE = r'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>CampusFlow | University ERP</title>
<style>
:root{--bg:#f4f7fb;--surface:#fff;--surface2:#f8fafc;--text:#172033;--muted:#718096;--line:#e6ebf2;--primary:#315efb;--primary2:#2448d8;--nav:#111b33;--green:#15966a;--red:#d94b58;--shadow:0 12px 32px rgba(25,42,75,.06)}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:14px Inter,ui-sans-serif,system-ui,-apple-system,Segoe UI,Arial,sans-serif}a{text-decoration:none;color:inherit}.layout{min-height:100vh;display:grid;grid-template-columns:248px 1fr}.sidebar{background:var(--nav);color:#dbe4f5;padding:26px 18px;display:flex;flex-direction:column;gap:28px}.brand{display:flex;align-items:center;gap:11px;padding:0 9px}.brandmark{width:38px;height:38px;border-radius:12px;background:linear-gradient(135deg,#5d7cff,#315efb);display:grid;place-items:center;color:white;font-weight:800;font-size:18px}.brand strong{font-size:16px;letter-spacing:.2px;color:white}.brand small{display:block;color:#9eacc6;font-size:11px;margin-top:2px}.navlabel{font-size:10px;letter-spacing:1.5px;color:#8090ad;padding:0 12px;margin-bottom:-15px}.nav a{display:flex;align-items:center;gap:12px;padding:12px;border-radius:10px;color:#b9c5da;margin:4px 0}.nav a.active,.nav a:hover{background:#243454;color:white}.nav .ico{width:20px;text-align:center;font-size:16px}.sidebottom{margin-top:auto;border-top:1px solid #293653;padding:17px 10px 0;color:#98a7c1;font-size:12px;line-height:1.6}.main{min-width:0}.topbar{height:76px;background:var(--surface);border-bottom:1px solid var(--line);display:flex;align-items:center;justify-content:space-between;padding:0 36px}.crumb{color:var(--muted);font-size:13px}.crumb b{color:var(--text);font-weight:650}.user{display:flex;align-items:center;gap:10px}.avatar{width:36px;height:36px;border-radius:50%;display:grid;place-items:center;background:#e9efff;color:var(--primary);font-weight:750}.user small{display:block;color:var(--muted);font-size:11px}.content{max-width:1440px;margin:auto;padding:32px 36px 50px}.heading{display:flex;justify-content:space-between;align-items:flex-end;gap:18px;margin-bottom:25px}.eyebrow{color:var(--primary);font-weight:750;font-size:11px;letter-spacing:1.4px;text-transform:uppercase}.heading h1{font-size:27px;letter-spacing:-.7px;margin:7px 0 5px}.sub{color:var(--muted);margin:0}.date{color:var(--muted);font-size:12px;background:var(--surface);border:1px solid var(--line);padding:10px 13px;border-radius:10px;white-space:nowrap}.stats{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:16px;margin-bottom:22px}.card,.panel{background:var(--surface);border:1px solid var(--line);border-radius:15px;box-shadow:var(--shadow)}.stat{padding:19px}.stathead{display:flex;justify-content:space-between;align-items:center;color:var(--muted);font-size:12px}.staticon{width:34px;height:34px;border-radius:10px;background:#edf2ff;color:var(--primary);display:grid;place-items:center;font-size:16px}.statnum{font-size:27px;font-weight:760;letter-spacing:-.7px;margin:12px 0 3px}.statfoot{font-size:11px;color:var(--muted)}.columns{display:grid;grid-template-columns:minmax(0,1.55fr) minmax(300px,.85fr);gap:18px;align-items:start}.panel{padding:21px;margin-bottom:18px}.panelhead{display:flex;align-items:center;justify-content:space-between;gap:12px;margin-bottom:17px}.panel h2{font-size:15px;margin:0;letter-spacing:-.2px}.hint{font-size:11px;color:var(--muted)}.search{width:210px;max-width:48%;border:1px solid var(--line);background:var(--surface2);border-radius:9px;padding:9px 11px;font:inherit;outline:none}.search:focus,input:focus,select:focus{border-color:#9bb0ff;box-shadow:0 0 0 3px #315efb16}table{width:100%;border-collapse:collapse;text-align:left}th{font-size:10px;letter-spacing:.8px;text-transform:uppercase;color:#8793a6;font-weight:700;padding:11px 9px;border-bottom:1px solid var(--line)}td{padding:13px 9px;border-bottom:1px solid #eff2f6;font-size:12px}tr:last-child td{border-bottom:0}.person{display:flex;align-items:center;gap:9px;font-weight:650}.miniavatar{width:29px;height:29px;border-radius:9px;background:#edf2ff;color:var(--primary);display:grid;place-items:center;font-size:10px;font-weight:800}.pill{display:inline-flex;padding:5px 8px;border-radius:20px;background:#eaf8f2;color:var(--green);font-size:10px;font-weight:700}.pill.low{background:#fff1e9;color:#c36a27}.formgrid{display:grid;grid-template-columns:1fr 1fr;gap:11px}.field{display:flex;flex-direction:column;gap:6px}.field.full{grid-column:1/-1}.field label{font-size:11px;color:#64748b;font-weight:650}.field input,.field select{width:100%;padding:10px 11px;border:1px solid var(--line);border-radius:9px;background:white;color:var(--text);font:inherit;outline:none}.btn{border:0;border-radius:9px;background:var(--primary);color:white;padding:10px 15px;font:inherit;font-size:12px;font-weight:700;cursor:pointer}.btn:hover{background:var(--primary2)}.btn.full{width:100%;margin-top:13px}.flash{padding:11px 13px;border-radius:9px;background:#fff5e8;color:#9a5b13;margin-bottom:16px;font-size:12px}.activity{display:flex;flex-direction:column;gap:13px}.activityrow{display:flex;align-items:center;gap:10px}.dot{width:8px;height:8px;border-radius:50%;background:var(--green);flex:none}.activityrow b{font-size:12px}.activityrow small{display:block;color:var(--muted);font-size:10px;margin-top:2px}.amount{font-weight:750;margin-left:auto;font-size:12px}.footer{text-align:center;color:#99a3b3;font-size:10px;padding:8px}.back{color:var(--muted);font-size:12px}.back:hover{color:var(--primary)}
@media(max-width:1050px){.stats{grid-template-columns:repeat(2,1fr)}.columns{grid-template-columns:1fr}}
@media(max-width:700px){.layout{grid-template-columns:1fr}.sidebar{padding:14px;gap:14px}.navlabel,.sidebottom{display:none}.nav{display:flex;overflow:auto}.nav a{white-space:nowrap;padding:9px}.topbar{height:62px;padding:0 17px}.content{padding:23px 16px}.heading{align-items:flex-start;flex-direction:column}.heading h1{font-size:23px}.stats{gap:10px}.stat{padding:14px}.statnum{font-size:23px}.panel{padding:15px;overflow:hidden}.search{max-width:52%}table{min-width:520px}.tablewrap{overflow:auto}.formgrid{grid-template-columns:1fr}.field.full{grid-column:auto}}

/* BLACK & GOLD PREMIUM SKIN */
:root{--bg:#090909;--surface:#141414;--surface2:#1c1a16;--text:#f5f1e8;--muted:#aaa397;--line:#393329;--primary:#d6ad55;--primary2:#f0d38b;--nav:#100f0c;--green:#c6a45b;--red:#d97765;--shadow:0 16px 42px rgba(0,0,0,.25)}
body{background:radial-gradient(circle at 90% 0%,rgba(214,173,85,.10),transparent 25%),var(--bg);color:var(--text)}
.sidebar{background:#100f0c;color:#e8dfca;border-right:1px solid #393329}
.brandmark{background:linear-gradient(135deg,#f0d38b,#a77a27);color:#17120a}
.brand strong{color:#f5f1e8}.brand small,.navlabel{color:#aa9871}
.nav a{color:#c4b99f}.nav a.active,.nav a:hover{background:rgba(214,173,85,.15);color:#f0d38b}
.sidebottom{border-color:#393329;color:#aa9f89}
.topbar,.card,.panel,.date{background:var(--surface);border-color:var(--line);color:var(--text)}
.eyebrow{color:var(--gold,#d6ad55)}
.stat,.panel{box-shadow:var(--shadow)}
.staticon,.miniavatar,.avatar{background:rgba(214,173,85,.15);color:#f0d38b}
.statnum{color:#f5f1e8}
th{color:#b6a987;border-color:var(--line)}td{border-color:#302c24;color:#e7e0d3}
.field label,.hint,.crumb,.sub,.statfoot,.date{color:#aaa397}
.field input,.field select,.search{background:#100f0c;border-color:#51452e;color:#f5f1e8}
.btn{background:linear-gradient(135deg,#f0d38b,#d6ad55);color:#17120a}
.btn:hover{background:#f5dfa7}
.pill{background:rgba(214,173,85,.16);color:#f0d38b}.pill.low{background:rgba(217,119,101,.15);color:#e59a8c}
.flash{background:rgba(214,173,85,.12);color:#f0d38b}
.back{color:#d6ad55}.back:hover{color:#f0d38b}
.footer{color:#8e8575}

</style></head><body><div class="layout">
<aside class="sidebar"><div class="brand"><div class="brandmark">C</div><div><strong>CampusFlow</strong><small>UNIVERSITY ERP</small></div></div>
<div class="navlabel">WORKSPACE</div><nav class="nav"><a class="active" href="/"><span class="ico">▦</span> Overview</a><a href="#students"><span class="ico">♙</span> Students</a><a href="#attendance"><span class="ico">◷</span> Attendance</a><a href="#fees"><span class="ico">₹</span> Fee Records</a></nav>
<div class="sidebottom">CampusFlow ERP · Student operations<br>Educational demonstration</div></aside>
<main class="main"><header class="topbar"><div class="crumb">Workspace&nbsp; / &nbsp;<b>Overview</b></div><div class="user"><div class="avatar">AD</div><div><b style="font-size:12px">Administrator</b><small>Campus management</small></div></div></header>
<section class="content"><div class="heading"><div><div class="eyebrow">Campus administration</div><h1>Good day, Administrator</h1><p class="sub">Here’s what’s happening across your campus today.</p></div><div class="date">● &nbsp; Live local database</div></div>
{% for message in get_flashed_messages() %}<div class="flash">{{message}}</div>{% endfor %}
<div class="stats"><div class="card stat"><div class="stathead">Total students <span class="staticon">♙</span></div><div class="statnum">{{students|length}}</div><div class="statfoot">Registered student records</div></div><div class="card stat"><div class="stathead">Attendance entries <span class="staticon">◷</span></div><div class="statnum">{{attendance_count}}</div><div class="statfoot">All recorded sessions</div></div><div class="card stat"><div class="stathead">Fee collections <span class="staticon">₹</span></div><div class="statnum">₹{{'{:,.0f}'.format(total_fees)}}</div><div class="statfoot">Total payments recorded</div></div><div class="card stat"><div class="stathead">Average attendance <span class="staticon">％</span></div><div class="statnum">{{average_attendance}}%</div><div class="statfoot">Across students with records</div></div></div>
<div class="columns"><div><section class="panel" id="students"><div class="panelhead"><div><h2>Student directory</h2><div class="hint">Manage registered students and attendance rates</div></div><input id="studentSearch" class="search" placeholder="Search students…" oninput="filterStudents()"></div><div class="tablewrap"><table id="studentTable"><thead><tr><th>Student</th><th>Roll number</th><th>Department</th><th>Attendance</th></tr></thead><tbody>{% for s in students %}<tr><td><div class="person"><span class="miniavatar">{{s['name'][:1]|upper}}</span>{{s['name']}}</div></td><td>{{s['roll']}}</td><td>{{s['branch']}}</td><td><span class="pill {% if rates[s['id']] < 75 %}low{% endif %}">{{rates[s['id']]|int}}%</span></td></tr>{% else %}<tr><td colspan="4">No students found. Add the first student using the form.</td></tr>{% endfor %}</tbody></table></div></section>
<section class="panel" id="attendance"><div class="panelhead"><div><h2>Mark attendance</h2><div class="hint">Record a student's attendance for today</div></div></div><form method="post" action="/attendance"><div class="formgrid"><div class="field full"><label>STUDENT</label><select name="sid" required>{% for s in students %}<option value="{{s['id']}}">{{s['name']}} · {{s['roll']}}</option>{% endfor %}</select></div><div class="field"><label>STATUS</label><select name="status"><option>Present</option><option>Absent</option></select></div><div class="field"><label>DATE</label><input value="Today" disabled></div></div><button class="btn full" type="submit">Save attendance record</button></form></section></div>
<div><section class="panel"><div class="panelhead"><div><h2>Add a student</h2><div class="hint">Create a new student profile</div></div></div><form method="post" action="/student"><div class="formgrid"><div class="field full"><label>FULL NAME</label><input name="name" placeholder="e.g. Rahul Kumar" required maxlength="80"></div><div class="field"><label>ROLL NUMBER</label><input name="roll" placeholder="e.g. CSE003" required maxlength="30"></div><div class="field"><label>DEPARTMENT</label><input name="branch" placeholder="e.g. Computer Science" required maxlength="60"></div></div><button class="btn full" type="submit">＋ Add student</button></form></section>
<section class="panel" id="fees"><div class="panelhead"><div><h2>Record fee payment</h2><div class="hint">Add a payment to the student ledger</div></div></div><form method="post" action="/fee"><div class="field"><label>STUDENT</label><select name="sid" required>{% for s in students %}<option value="{{s['id']}}">{{s['name']}} · {{s['roll']}}</option>{% endfor %}</select></div><div class="field" style="margin-top:11px"><label>AMOUNT (INR)</label><input name="amount" type="number" min="1" step="0.01" placeholder="Enter amount" required></div><button class="btn full" type="submit">Record payment</button></form><div style="height:1px;background:var(--line);margin:19px 0"></div><div class="panelhead"><h2>Recent payments</h2><span class="hint">Latest 4</span></div><div class="activity">{% for f in recent_fees %}<div class="activityrow"><span class="dot"></span><div><b>{{f['name']}}</b><small>{{f['paid_on']}}</small></div><span class="amount">₹{{'{:,.0f}'.format(f['amount'])}}</span></div>{% else %}<div class="hint">No payments recorded yet.</div>{% endfor %}</div></section></div></div>
<div class="footer">CampusFlow ERP · Demo data is stored locally on this computer. Use fictional student information.</div></section></main></div>
<script>function filterStudents(){const q=document.getElementById('studentSearch').value.toLowerCase();document.querySelectorAll('#studentTable tbody tr').forEach(r=>r.style.display=r.innerText.toLowerCase().includes(q)?'':'none')}</script></body></html>'''

@app.get('/')
def home():
    con = db()
    students = con.execute('SELECT * FROM students ORDER BY id DESC').fetchall()
    attendance_count = con.execute('SELECT COUNT(*) FROM attendance').fetchone()[0]
    total_fees = con.execute('SELECT COALESCE(SUM(amount),0) FROM fees').fetchone()[0]
    rates = {}
    percentages = []
    for s in students:
        total = con.execute('SELECT COUNT(*) FROM attendance WHERE student_id=?',(s['id'],)).fetchone()[0]
        present = con.execute("SELECT COUNT(*) FROM attendance WHERE student_id=? AND status='Present'",(s['id'],)).fetchone()[0]
        rates[s['id']] = round(present*100/total) if total else 0
        if total: percentages.append(present*100/total)
    average_attendance = round(sum(percentages)/len(percentages)) if percentages else 0
    recent_fees = con.execute('SELECT s.name,f.amount,f.paid_on FROM fees f JOIN students s ON s.id=f.student_id ORDER BY f.id DESC LIMIT 4').fetchall()
    con.close()
    return render_template_string(PAGE, students=students, attendance_count=attendance_count,
        total_fees=total_fees, rates=rates, average_attendance=average_attendance, recent_fees=recent_fees)

@app.post('/student')
def add_student():
    name, roll, branch = (request.form.get(k,'').strip() for k in ('name','roll','branch'))
    if not all((name,roll,branch)):
        flash('Please complete all student details.')
    else:
        con=db()
        try:
            con.execute('INSERT INTO students(name,roll,branch) VALUES(?,?,?)',(name,roll,branch))
            con.commit(); flash(f'{name} was added successfully.')
        except sqlite3.IntegrityError:
            flash('That roll number already exists. Please use a unique roll number.')
        finally: con.close()
    return redirect('/#students')

@app.post('/attendance')
def mark_attendance():
    con=db()
    sid=request.form.get('sid',''); status=request.form.get('status','Present')
    if status not in ('Present','Absent') or not sid.isdigit() or not con.execute('SELECT 1 FROM students WHERE id=?',(sid,)).fetchone():
        flash('Please select a valid student and attendance status.')
    else:
        con.execute('INSERT INTO attendance(student_id,status) VALUES(?,?)',(sid,status)); con.commit(); flash('Attendance saved successfully.')
    con.close(); return redirect('/#attendance')

@app.post('/fee')
def record_fee():
    sid=request.form.get('sid',''); amount=request.form.get('amount','')
    con=db()
    try:
        value=float(amount)
        if not sid.isdigit() or value<=0 or not con.execute('SELECT 1 FROM students WHERE id=?',(sid,)).fetchone(): raise ValueError
        con.execute('INSERT INTO fees(student_id,amount) VALUES(?,?)',(sid,value)); con.commit(); flash('Fee payment recorded successfully.')
    except (ValueError, TypeError): flash('Enter a valid student and positive payment amount.')
    con.close(); return redirect('/#fees')

if __name__ == '__main__':
    app.run(host='127.0.0.1', port=int(os.environ.get('PORT','5000')), debug=False)
