from flask import Flask, request, render_template
import sqlite3
import pandas as pd

app = Flask(__name__)

# =========================================
# DATABASE INITIALIZATION
# =========================================

def init_db():

    conn = sqlite3.connect('students.db')

    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS students (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            name TEXT,

            maths INTEGER,

            science INTEGER,

            english INTEGER
        )
    ''')

    conn.commit()

    conn.close()


# =========================================
# HOME PAGE
# =========================================

@app.route('/')
def home():

    return render_template('index.html')


# =========================================
# ANALYTICS PAGE
# =========================================

@app.route('/analytics_page')
def analytics_page():

    return render_template('analytics.html')


# =========================================
# ADD STUDENT API
# =========================================

@app.route('/add_student', methods=['POST'])
def add_student():

    data = request.json

    conn = sqlite3.connect('students.db')

    cursor = conn.cursor()

    cursor.execute('''
        INSERT INTO students (

            name,
            maths,
            science,
            english

        )

        VALUES (?, ?, ?, ?)

    ''', (

        data['name'],
        data['maths'],
        data['science'],
        data['english']

    ))

    conn.commit()

    conn.close()

    return {
        "message": "Student added successfully"
    }


# =========================================
# VIEW ALL STUDENTS API
# =========================================

@app.route('/students', methods=['GET'])
def get_students():

    conn = sqlite3.connect('students.db')

    cursor = conn.cursor()

    cursor.execute("SELECT * FROM students")

    students = cursor.fetchall()

    conn.close()

    student_list = []

    for student in students:

        student_data = {

            "id": student[0],

            "name": student[1],

            "maths": student[2],

            "science": student[3],

            "english": student[4]
        }

        student_list.append(student_data)

    return {
        "students": student_list
    }


# =========================================
# ANALYTICS API
# =========================================

@app.route('/analytics', methods=['GET'])
def analytics():

    conn = sqlite3.connect('students.db')

    df = pd.read_sql_query(
        "SELECT * FROM students",
        conn
    )

    conn.close()

    # CHECK EMPTY DATABASE

    if df.empty:

        return {
            "message": "No student data found"
        }

    # =====================================
    # TOTAL MARKS
    # =====================================

    df['total'] = (

        df['maths'] +

        df['science'] +

        df['english']
    )

    # =====================================
    # PERCENTAGE
    # =====================================

    df['percentage'] = round(
        df['total'] / 3,
        2
    )

    # =====================================
    # GRADE SYSTEM
    # =====================================

    def calculate_grade(percentage):

        if percentage >= 90:
            return 'A+'

        elif percentage >= 75:
            return 'A'

        elif percentage >= 60:
            return 'B'

        elif percentage >= 40:
            return 'C'

        else:
            return 'Fail'

    df['grade'] = df['percentage'].apply(
        calculate_grade
    )

    # =====================================
    # AVERAGE MARKS
    # =====================================

    average_marks = round(
        df['total'].mean(),
        2
    )

    # =====================================
    # SUBJECT AVERAGES
    # =====================================

    maths_avg = round(
        df['maths'].mean(),
        2
    )

    science_avg = round(
        df['science'].mean(),
        2
    )

    english_avg = round(
        df['english'].mean(),
        2
    )

    # =====================================
    # OVERALL TOPPER
    # =====================================

    topper = df.loc[
        df['total'].idxmax()
    ]

    # =====================================
    # SUBJECT TOPPERS
    # =====================================

    maths_topper = df.loc[
        df['maths'].idxmax()
    ]

    science_topper = df.loc[
        df['science'].idxmax()
    ]

    english_topper = df.loc[
        df['english'].idxmax()
    ]

    # =====================================
    # PASS / FAIL
    # =====================================

    pass_students = len(
        df[df['percentage'] >= 35]
    )

    fail_students = len(
        df[df['percentage'] < 35]
    )

    # =====================================
    # PASS PERCENTAGE
    # =====================================

    pass_percentage = round(

        (pass_students / len(df)) * 100,

        2
    )

    # =====================================
    # GRADE DISTRIBUTION
    # =====================================

    grade_counts = (
        df['grade']
        .value_counts()
        .to_dict()
    )

    # =====================================
    # PERFORMANCE CATEGORIES
    # =====================================

    excellent_students = len(

        df[df['percentage'] >= 85]
    )

    average_students = len(

        df[
            (df['percentage'] >= 50) &
            (df['percentage'] < 85)
        ]
    )

    weak_students = len(

        df[df['percentage'] < 50]
    )

    # =====================================
    # FINAL RESPONSE
    # =====================================

    return {

        "total_students": len(df),

        "average_total_marks": average_marks,

        "subject_averages": {

            "maths": maths_avg,

            "science": science_avg,

            "english": english_avg
        },

        "topper": {

            "name": topper['name'],

            "total_marks": int(
                topper['total']
            ),

            "percentage": float(
                topper['percentage']
            )
        },

        "subject_toppers": {

            "maths": maths_topper['name'],

            "science": science_topper['name'],

            "english": english_topper['name']
        },

        "grade_distribution": grade_counts,

        "performance_categories": {

            "excellent": excellent_students,

            "average": average_students,

            "weak": weak_students
        },

        "highest_total_marks": int(
            df['total'].max()
        ),

        "lowest_total_marks": int(
            df['total'].min()
        ),

        "pass_students": int(
            pass_students
        ),

        "fail_students": int(
            fail_students
        ),

        "pass_percentage": pass_percentage
    }


# =========================================
# TOPPER API
# =========================================

@app.route('/topper', methods=['GET'])
def topper():

    conn = sqlite3.connect('students.db')

    df = pd.read_sql_query(
        "SELECT * FROM students",
        conn
    )

    conn.close()

    if df.empty:

        return {
            "message": "No student data found"
        }

    df['total'] = (

        df['maths'] +

        df['science'] +

        df['english']
    )

    topper_student = df.loc[
        df['total'].idxmax()
    ]

    return {

        "name": topper_student['name'],

        "maths": int(
            topper_student['maths']
        ),

        "science": int(
            topper_student['science']
        ),

        "english": int(
            topper_student['english']
        ),

        "total": int(
            topper_student['total']
        )
    }


# =========================================
# RUN APPLICATION
# =========================================

if __name__ == '__main__':

    init_db()

    app.run(debug=True)