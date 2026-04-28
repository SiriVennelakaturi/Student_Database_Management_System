#student management system
from flask import Flask,render_template,request,redirect
from flask_sqlalchemy import SQLAlchemy
app=Flask(__name__)
app.config["SQLALCHEMY_DATABASE_URI"]="sqlite:///users.db"
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"]=False
db=SQLAlchemy(app)
class Student(db.Model):
    id=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(100))
    age=db.Column(db.Integer)
    course=db.Column(db.String(100))
with app.app_context():
    db.create_all()
#Home page
# @app.route("/")
# def home():
#     students=Student.query.all()
#     return render_template("forms.html",students=students)
@app.route("/")
def home():

    page = request.args.get("page", 1, type=int)

    students = Student.query.paginate(page=page, per_page=3)

    return render_template("forms.html", students=students)
#add student
@app.route("/add",methods=["POST"])
def add():
    name=request.form["name"]
    age=request.form["age"]
    course=request.form["course"]
    student=Student(name=name,age=age,course=course)
    db.session.add(student)
    db.session.commit()
    return redirect("/")
@app.route("/delete/<int:id>")
def delete(id):
    student=Student.query.get(id)
    if student:
        db.session.delete(student)
        db.session.commit()
        return redirect("/")
    else:
        return "user not found"
@app.route("/edit/<int:id>")
def edit(id):
    student=Student.query.get(id)
    return render_template("edit.html",student=student)
@app.route("/update/<int:id>",methods=["POST"])
def update(id):
    name=request.form["name"]
    age=request.form["age"]
    course=request.form["course"]
    student=Student.query.get(id)
    student.name=name
    student.age=age
    student.course=course
    db.session.commit()
    return redirect("/")
@app.route("/filter",methods=["GET"])
def filter():
    age=request.args.get("age")
    course=request.args.get("course")
    page=request.args.get("page",1,type=int)
    query=Student.query
    if age and age.strip() != "":
        query = query.filter(Student.age > int(age))

    
    if course and course.strip() != "":
        
        query = query.filter(Student.course.ilike(f"%{course.strip()}%"))

    students=query.paginate(page=page,per_page=3)
    return render_template("forms.html",students=students)
# @app.route("/students/<int:page>")
# def students(page):
#     per_page=3
#     students=Student.query.limit(per_page).offset((page-1)*per_page).all()
#     if not students:
#         return "no more students"
#     output=""
#     for s in students:
#         output+=f"name:{s.name} - age:{s.age} - course:{s.course}<br>"
#     prev_page=page-1 if page>1 else 1
#     next_page=page+1
#     output+="<br>"
#     output+=f'<a href="/students/{prev_page}">Previous</a> | '
#     output += f'<a href="/students/{next_page}">Next</a>'
#     return render_template("forms.html",students=students)

    
    
    
if __name__=="__main__":
    app.run(debug=True)
    