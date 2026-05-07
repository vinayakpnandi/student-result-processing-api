# Student Result Processing API with Analytics

This is a full-stack student result management and analytics project developed using Flask, SQLite, Pandas, HTML, CSS, and JavaScript.

The project is designed to store student marks, process academic results, and generate useful analytics such as topper details, grade distribution, pass percentage, subject averages, and performance insights.

It also includes a frontend dashboard connected with REST APIs for displaying student analytics in a simple and interactive way.

---

## Features

- Add student records
- Store student data in SQLite database
- View all student details
- Generate analytics automatically
- Calculate percentages and grades
- Identify overall and subject toppers
- Pass/fail analysis
- Performance categorization
- Responsive analytics dashboard
- REST API integration

---

## Technologies Used

- Python
- Flask
- SQLite
- Pandas
- HTML
- CSS
- JavaScript

---

## APIs Used

| Endpoint | Method | Purpose |
|----------|---------|----------|
| `/add_student` | POST | Add student data |
| `/students` | GET | View all students |
| `/analytics` | GET | Get analytics data |
| `/topper` | GET | View topper details |

---

## Analytics Included

The system performs:
- Percentage calculation
- Grade calculation
- Subject-wise average calculation
- Overall topper detection
- Subject topper analysis
- Pass percentage analysis
- Grade distribution analysis
- Student performance categorization

---

## Project Structure

```text
student_result_api
│
├── app.py
├── requirements.txt
├── students.db
├── README.md
│
├── templates
│   ├── index.html
│   └── analytics.html
│
├── static
│   └── style.css
│
└── screenshots