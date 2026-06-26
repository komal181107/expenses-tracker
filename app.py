from flask import Flask, render_template, request, session, redirect
from datetime import datetime
import sqlite3

app = Flask(__name__)
app.secret_key = "expensetracker"

@app.route('/', methods=['GET', 'POST'])
def login():

    if request.method == 'POST':

        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=? AND password=?",
            (email, password)
        )

        user = cursor.fetchone()
        conn.close()

        if user:

            session['email'] = email

            login_time = datetime.now().strftime("%d-%m-%Y %I:%M %p")

            conn = sqlite3.connect("database.db")
            cursor = conn.cursor()

            cursor.execute(
                "INSERT INTO login_history(email, login_time) VALUES(?, ?)",
                (email, login_time)
            )

            conn.commit()
            conn.close()

            return redirect('/dashboard')

        else:
            return "Invalid Email or Password"

    return render_template("login.html")

       


            
            




@app.route('/register', methods=['GET','POST'])
def register():

    if request.method == 'POST':

        name = request.form['name']
        email = request.form['email']
        password = request.form['password']

        conn = sqlite3.connect("database.db")
        cursor = conn.cursor()

        cursor.execute(
            "SELECT * FROM users WHERE email=?",
            (email,)
        )

        existing_user = cursor.fetchone()

        if existing_user:
            conn.close()
            return "Email Already Registered"

        cursor.execute(
            "INSERT INTO users(name,email,password) VALUES(?,?,?)",
            (name,email,password)
        )

        conn.commit()
        conn.close()

        return "Registration Successful"

    return render_template('register.html')



@app.route('/dashboard')
def dashboard():

    if 'email' not in session:
        return "Please Login First"

    return render_template("dashboard.html")

@app.route('/add_expense', methods=['POST'])
def add_expense():

    email = session['email']

    category = request.form['category']
    description = request.form['description']
    amount = request.form['amount']


    date = datetime.now().strftime("%d-%m-%Y")

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "INSERT INTO expenses(email,category,description,amount,date) VALUES(?,?,?,?,?)",
        (email,category,description,amount,date)
    )

    conn.commit()
    conn.close()

    return "Expense Added Successfully"


@app.route('/expenses')
def expenses():

    email = session['email']

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "SELECT id,category,description,amount,date FROM expenses WHERE email=?",
        (email,)
    )

    data = cursor.fetchall()

    total = 0

    for expense in data:
        total += expense[3]

    conn.close()

    return render_template(
        "expenses.html",
        expenses=data,
        total=total
    )

   


@app.route('/delete/<int:id>')
def delete_expense(id):

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute(
        "DELETE FROM expenses WHERE id=?",
        (id,)
    )

    conn.commit()
    conn.close()

    return redirect('/expenses')


@app.route('/admin')
def admin():

    conn = sqlite3.connect("database.db")
    cursor = conn.cursor()

    cursor.execute("SELECT * FROM users")
    users = cursor.fetchall()

    cursor.execute("SELECT * FROM expenses")
    expenses = cursor.fetchall()

    cursor.execute( "SELECT * FROM login_history")
    history = cursor.fetchall()

    total_users = len(users)
    total_expenses = len(expenses)

    conn.close()

    return render_template(
        "admin.html",
        users=users,
        expenses=expenses,
        total_users=total_users,
        total_expenses=total_expenses
    )

@app.route('/logout')
def logout():
    session.pop('email', None)
    return redirect('/')


if __name__ == '__main__':
    app.run(debug=True)