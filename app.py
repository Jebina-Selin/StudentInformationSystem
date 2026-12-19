from flask import Flask, render_template, request, redirect

app = Flask(__name__)

students = [
    {"name": "John", "regno": 101, "cgpa": 8.5},
    {"name": "Arun", "regno": 102, "cgpa": 9.5}
]

# Display students
@app.route('/')
def home():
    return render_template('index.html', students=students)


# Add student
@app.route('/addStudent', methods=['POST'])
def save():
    student = {
        "name": request.form['name'],
        "regno": request.form['regno'],
        "cgpa": request.form['cgpa']
    }

    students.append(student)

    return redirect('/')


# Delete student
@app.route('/delete/<student_name>')
def delete(student_name):
    global students

    students = [
        s for s in students
        if s['name'] != student_name
    ]

    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)