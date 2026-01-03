from flask import Flask ,redirect,render_template,request, url_for

import mysql.connector


app=Flask(__name__)
# Database connection 
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="23January2007",
    database="campus_helpdesk"
)

cursor = db.cursor()


@app.route('/')
def home():
    return render_template('index.html')

#route to store complaint data
@app.route('/submit',methods=['POST'])
def submit_complaint():
    name=request.form['student_name']
    issue=request.form['issue_type']
    desc=request.form['description']

    sql="INSERT INTO complaints (student_name, issue_type, description) VALUES (%s, %s, %s)"
    values=(name,issue,desc)
    cursor.execute(sql,values)
    db.commit()
    return "Complaint Submitted Successfully!"

# Route to display all complaints 
@app.route('/view')
def view_complaints():
    cursor.execute("SELECT * FROM complaints ORDER BY created_at DESC")
    data=cursor.fetchall()
    return render_template("view_complaints.html",complaints=data)

@app.route('/delete/<int:id>')
def delete(id):
    cursor=db.cursor()
    cursor.execute("DELETE FROM complaints WHERE id = %s", (id,))
    db.commit()
    cursor.close()
    return redirect('/view')

@app.route('/update/<int:id>', methods=['GET', 'POST'])
def update_complaint(id):
    if request.method == 'POST':
        name = request.form['Student_name']
        issue = request.form['issue_type']
        desc = request.form['description']

        cursor.execute("UPDATE complaints SET student_name = %s, issue_type = %s, description = %s WHERE id = %s", (name, issue, desc, id))
        db.commit()
        return redirect('/view')

    cursor.execute("SELECT * FROM complaints WHERE id = %s", (id,))
    data = cursor.fetchone()
    return render_template("update_complaint.html", c=data)

if __name__=='__main__':
    app.run(debug=True)

    
