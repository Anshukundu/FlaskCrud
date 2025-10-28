from flask import Flask,render_template,request,redirect
from flask_sqlalchemy import SQLAlchemy


app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI']="sqlite:///employee.db"

db=SQLAlchemy(app)
app.app_context().push()

class Employee(db.Model):
    sno=db.Column(db.Integer,primary_key=True)
    name=db.Column(db.String(200),nullable=False)
    email=db.Column(db.String(500),nullable=False)

@app.route("/delete/<int:sno>")
def delete(sno):
    empp=Employee.query.filter_by(sno=sno).first()
    db.session.delete(empp)
    db.session.commit()
    return redirect("/")

@app.route("/update/<int:sno>",methods=['GET','POST'])
def update(sno):
    if request.method=='POST':
        name=request.form['name']
        email=request.form['email']
        empp=Employee.query.filter_by(sno=sno).first()
        empp.name=name
        empp.email=email
        db.session.add(empp)
        db.session.commit()
        return redirect("/")
    empp=Employee.query.filter_by(sno=sno).first()
    return render_template("update.html", empp=empp)

@app.route("/",methods=['GET','POST'])
def home():
    if request.method=='POST':
        name=request.form['name']
        email=request.form['email']
        #return "<p>Hello, World!<br>This is Python class</p>"
        emp=Employee(name=name, email=email)
        db.session.add(emp)
        db.session.commit()
    all_emp=Employee.query.all()
    return render_template("home.html",all_emp=all_emp)

@app.route("/about")
def about():
    #return "<p>This is about page</p>"
    return render_template("about.html")

@app.route("/contact")
def contact():
    #return "<p>This is contact page</p>"
    return render_template("contact.html")



if __name__=='__main__':
    app.run(debug=True)
