from flask import Flask,request,render_template_string
app=Flask(__name__)
Q=[("Which data structure follows FIFO?",["Stack","Queue","Tree","Graph"],1),("Which keyword defines a Python function?",["func","define","def","function"],2),("Binary search time complexity?",["O(n)","O(log n)","O(n^2)","O(1)"],1),("Which HTML tag creates a hyperlink?",["link","a","href","url"],1),("Which language is widely used for system programming?",["CSS","HTML","C","SQL"],2)]
PAGE="""<!doctype html><meta name=viewport content='width=device-width,initial-scale=1'><link rel=stylesheet href=/static/style.css><div class=wrap><a href=http://127.0.0.1:8000/>← Portfolio</a><p class=muted>TIMED MCQ PRACTICE · AUTOMATIC EVALUATION</p><h1>ExamPro</h1>{% if score is not none %}<div class=panel><h2>Score: {{score}} / {{total}}</h2><h3>Answer review</h3>{% for q in questions %}<p><b>{{q[0]}}</b><br>Correct: {{q[1][q[2]]}}</p>{% endfor %}<a href=/>Try again</a></div>{% else %}<div class=panel><p>Five-question demo quiz. Suggested time limit: 10 minutes.</p><form method=post action=/submit>{% for q in questions %}{% set qi = loop.index0 %}<div class=panel><b>{{loop.index}}. {{q[0]}}</b>{% for opt in q[1] %}<label style='display:block;margin:10px'><input type=radio name=q{{qi}} value={{loop.index0}} required> {{opt}}</label>{% endfor %}</div>{% endfor %}<button>Submit test</button></form></div>{% endif %}</div>"""
@app.get("/")
def home():return render_template_string(PAGE,score=None,questions=Q)
@app.post("/submit")
def submit():
 score=sum(1 for i,q in enumerate(Q) if request.form.get("q"+str(i))==str(q[2]));return render_template_string(PAGE,score=score,total=len(Q),questions=Q)
if __name__=="__main__":
 app.run(host="127.0.0.1", port=int(__import__("os").environ.get("PORT", "5000")), debug=False)
