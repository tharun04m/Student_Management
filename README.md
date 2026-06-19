#  Student Management System

A web-based Student Management System built using **Python Flask** and **MySQL**. This application allows users to manage student records through a simple and user-friendly interface.

##  Features

- Add new student records
- View all students
- Delete student records
- MySQL database integration
- Responsive and clean user interface
- CRUD-based web application

##  Technologies Used

- Python
- Flask
- MySQL
- HTML5
- CSS3

##  Project Structure

```text
student-management-system/
│
├── app.py
├── templates/
│   └── index.html
│
├── static/
│   └── style.css
│
└── README.md
```

##  Database Setup

Create a database named `studentdb` and run:

```sql
CREATE DATABASE studentdb;

USE studentdb;

CREATE TABLE students (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100),
    age INT,
    course VARCHAR(100),
    email VARCHAR(100)
);
```

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone <your-github-repository-link>
cd student-management-system
```

### 2. Install Dependencies

```bash
pip install flask mysql-connector-python
```

### 3. Configure Database

Update the MySQL connection details in `app.py`:

```python
db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="YOUR_PASSWORD",
    database="studentdb"
)
```

### 4. Run the Application

```bash
python app.py
```

### 5. Open in Browser

```text
http://127.0.0.1:5000/
```

##  Screenshots

Add screenshots of:
- Home Page
- Add Student Form
- Student List Table

##  Learning Outcomes

This project demonstrates:

- Flask web development
- Database connectivity with MySQL
- CRUD operations
- HTML & CSS integration
- Backend and frontend interaction

##  Future Enhancements

- Update/Edit Student Records
- Student Search Functionality
- Authentication & Login System
- Dashboard Analytics
- Export Data to Excel/PDF

##  Author

**Mukkudi Tharun Kumar**

---

⭐ If you found this project useful, consider giving it a star on GitHub.
