from flask import Flask,request,render_template_string
import sqlite3
app=Flask(__name__)
JOBS=[("Python Intern","Example Labs",7.0),("Web Developer Intern","CampusTech",6.5),("Software Trainee","Demo Systems",7.5)]
def db():
 c=sqlite3.connect("placement.db");c.execute("CREATE TABLE IF NOT EXISTS profiles(id INTEGER PRIMARY KEY,name TEXT,branch TEXT,cgpa REAL,skills TEXT)");c.commit();return c
PAGE="""<!doctype html><meta name=viewport content='width=device-width,initial-scale=1'><link rel=stylesheet href=/static/style.css><div class=wrap><a href=http://127.0.0.1:8000/>← Portfolio</a><p class=muted>STUDENT PROFILES · JOB MATCHING</p><h1>PlacementHub</h1><div class=panel><h2>Create student profile</h2><form method=post><input name=name placeholder=Name required><input name=branch placeholder=Branch required><input name=cgpa type=number step=.1 min=0 max=10 placeholder=CGPA required><input name=skills placeholder='Skills, comma separated' required><button>Save profile</button></form></div><div class=panel><h2>Sample opportunities</h2>{% for j in jobs %}<p><b>{{j[0]}}</b> — {{j[1]}} · Minimum CGPA {{j[2]}}</p>{% endfor %}</div><div class=panel><h2>Profiles and eligibility</h2>{% for p in profiles %}<p><b>{{p[1]}}</b> · {{p[2]}} · CGPA {{p[3]}} · {{p[4]}}<br><span class=flash>Eligible: {% for j in jobs if p[3]>=j[2] %}{{j[0]}}; {% else %}No current match{% endfor %}</span></p>{% else %}<p>No profiles yet.</p>{% endfor %}</div></div>"""
@app.route("/",methods=["GET","POST"])
def home():
 c=db()
 if request.method=="POST":c.execute("INSERT INTO profiles(name,branch,cgpa,skills) VALUES(?,?,?,?)",(request.form["name"],request.form["branch"],float(request.form["cgpa"]),request.form["skills"]));c.commit()
 profiles=c.execute("SELECT * FROM profiles ORDER BY id DESC").fetchall();c.close();return render_template_string(PAGE,profiles=profiles,jobs=JOBS)
if __name__=="__main__":
 app.run(host="127.0.0.1", port=int(__import__("os").environ.get("PORT", "5000")), debug=False)
