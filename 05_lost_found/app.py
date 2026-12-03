from flask import Flask,request,redirect,render_template_string
import sqlite3
app=Flask(__name__)
def db():
 c=sqlite3.connect("lostfound.db");c.execute("CREATE TABLE IF NOT EXISTS items(id INTEGER PRIMARY KEY,item TEXT,category TEXT,place TEXT,kind TEXT)");c.execute("CREATE TABLE IF NOT EXISTS claims(id INTEGER PRIMARY KEY,item_id INTEGER,contact TEXT)");c.commit();return c
PAGE="""<!doctype html><meta name=viewport content='width=device-width,initial-scale=1'><link rel=stylesheet href=/static/style.css><div class=wrap><a href=http://127.0.0.1:8000/>← Portfolio</a><p class=muted>REPORT · SEARCH · CLAIM CAMPUS ITEMS</p><h1>Campus Lost & Found</h1><div class=panel><h2>Report an item</h2><form method=post action=/add><input name=item placeholder='Item name' required><input name=category placeholder=Category required><input name=place placeholder='Where lost / found' required><select name=kind><option>Found</option><option>Lost</option></select><button>Publish</button></form></div><div class=panel><h2>Search listings</h2><form><input name=q placeholder='Search item or category' value='{{q}}'><button>Search</button></form>{% for i in items %}<div class=panel><b>{{i[1]}}</b> · {{i[2]}} <span class=muted>({{i[4]}})</span><p class=muted>{{i[3]}}</p><form method=post action=/claim/{{i[0]}}><input name=contact placeholder='Student email / contact' required><button>Request claim</button></form></div>{% else %}<p>No matching listings.</p>{% endfor %}</div></div>"""
@app.get("/")
def home():
 q=request.args.get("q","");c=db();items=c.execute("SELECT * FROM items WHERE item LIKE ? OR category LIKE ? ORDER BY id DESC",("%"+q+"%","%"+q+"%")).fetchall();c.close();return render_template_string(PAGE,items=items,q=q)
@app.post("/add")
def add():
 c=db();c.execute("INSERT INTO items(item,category,place,kind) VALUES(?,?,?,?)",(request.form["item"],request.form["category"],request.form["place"],request.form["kind"]));c.commit();c.close();return redirect("/")
@app.post("/claim/<int:item_id>")
def claim(item_id):
 c=db();c.execute("INSERT INTO claims(item_id,contact) VALUES(?,?)",(item_id,request.form["contact"]));c.commit();c.close();return redirect("/")
if __name__=="__main__":
 app.run(host="127.0.0.1", port=int(__import__("os").environ.get("PORT", "5000")), debug=False)
