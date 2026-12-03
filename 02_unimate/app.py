from flask import Flask,request,render_template_string
app=Flask(__name__)
FAQ=[("attendance","Attendance rules vary by institution. Verify the latest ordinance and department notice."),("exam","Check the official student portal and department notice for exam form dates."),("fee","Verify fee amounts and deadlines on the official university portal or with accounts."),("library","Contact the campus library for issue, renewal and overdue rules."),("placement","Keep your resume, academic records and verified projects updated for placements."),("timetable","Use the latest timetable issued by your department; schedules can change.")]
def answer(q):
 for key,val in FAQ:
  if key in q.lower():return val
 return "I could not find a verified answer in the local FAQ. Please check the official university notice or ask your department."
PAGE="""<!doctype html><meta name=viewport content='width=device-width,initial-scale=1'><link rel=stylesheet href=/static/style.css><div class=wrap><a href=http://127.0.0.1:8000/>← Portfolio</a><p class=muted>UNIVERSITY FAQ · STUDENT SUPPORT</p><h1>UniMate Assistant</h1><div class=panel><h2>Ask UniMate</h2><form method=post><input name=q style='width:min(75%,520px)' placeholder='Ask about attendance, exam, fee, library...' required><button>Ask</button></form>{% if q %}<h3>{{q}}</h3><p>{{reply}}</p>{% endif %}<small class=muted>FAQ prototype using a local knowledge base. Connect an AI API and verified university documents to make it genuinely AI-powered.</small></div><div class=panel><h2>Supported topics</h2><p>Attendance · Exam · Fee · Library · Placement · Timetable</p></div></div>"""
@app.route("/",methods=["GET","POST"])
def home():
 q=request.form.get("q","");return render_template_string(PAGE,q=q,reply=answer(q) if q else "")
if __name__=="__main__":
 app.run(host="127.0.0.1", port=int(__import__("os").environ.get("PORT", "5000")), debug=False)
