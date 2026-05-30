from flask import Flask, render_template, request, redirect, url_for
import pyodbc

app = Flask(__name__)
# حط ده تحت سطر الـ imports مباشرة في app.py
EMPLOYEES = {
    1: "Ahmed Atef",
    2: "Ahmed Khaled",
    3: "Sarah John",
    4: "Mark Spencer",
    5: "Emily Watson",
    6: "David Miller",
    7: "John Doe",
    8: "Alice Johnson",
    9: "Robert Brown",
    10: "Michael Davis",
    11: "Linda Wilson",
    12: "Kevin Smith"
}


# إعدادات قاعدة البيانات
DB_PATH = r'E:\Python\project.accdb'
conn_str = f'DRIVER={{Microsoft Access Driver (*.mdb, *.accdb)}};DBQ={DB_PATH};'

def db_query(query, params):
    conn = pyodbc.connect(conn_str, autocommit=True)
    cursor = conn.cursor()
    cursor.execute(query, params)
    cursor.close()
    conn.close()


@app.route('/')
def home(): return render_template('index.html')

@app.route('/sales')
def sales(): return render_template('sales.html')

@app.route('/maint')
def maint(): return render_template('maint.html')

@app.route('/emp')
def emp(): return render_template('emp.html')

@app.route('/moto')
def moto(): return render_template('moto.html')

@app.route('/acc')
def acc(): return render_template('acc.html')

@app.route('/supp')
def supp(): return render_template('supp.html')

@app.route('/invoice')
def invoice(): return render_template('invoice.html')

@app.route('/customer')
def customer(): return render_template('customer.html')

# محرك الحفظ الشامل لكل الجداول
@app.route('/save/<folder>', methods=['POST'])
def save(folder):
   try:
        f1 = request.form.get('f1')
        f2 = request.form.get('f2')
        f3 = request.form.get('f3')
        f4 = request.form.get('emp_id')

        if folder == 'sales':
            db_query("INSERT INTO Sales (CustomerName, CarModel, Price, Emp_ID) VALUES (?, ?, ?, ?)", (f1, f2, f3, f4))
        elif folder == 'maint':
            db_query("INSERT INTO Maintenance (CarPlate, IssueDesc, MaintenanceCost, Emp_ID) VALUES (?, ?, ?, ?)", (f1, f2, f3, f4))
        elif folder == 'acc':
            db_query("INSERT INTO Accessories (ItemName, Quantity, ItemPrice, Emp_ID) VALUES (?, ?, ?, ?)", (f1, f2, f3, f4))
        elif folder == 'supp':
            db_query("INSERT INTO Support (TechName, Subject, Priority, Emp_ID) VALUES (?, ?, ?, ?)", (f1, f2, f3, f4))
        elif folder == 'moto':
            db_query("INSERT INTO Motorcycles (Brand, EngineCC, MotorPrice, Emp_ID) VALUES (?, ?, ?, ?)", (f1, f2, f3, f4))
        elif folder == 'emp':
            db_query("INSERT INTO Employees (EmpName, JobTitle, Salary) VALUES (?, ?, ?)", (f1, f2, f3))

        elif folder == 'moto':
            db_query("INSERT INTO Motorcycles (Brand, EngineCC, MotorPrice, Emp_ID) VALUES (?, ?, ?, ?)", (f1, f2, f3, f4))
        return render_template('index.html', msg=f"✅ تم الحفظ بنجاح في {folder}")

   except Exception as e:
        return render_template('index.html', msg=f"❌ خطأ: {str(e)}")
        
    
@app.route('/update/<folder>/<int:id>', methods=['POST'])
def update(folder, id):
    try:
        # استقبال البيانات الجديدة من الفورم
        f1 = request.form.get('f1')
        f2 = request.form.get('f2')
        f3 = request.form.get('f3')
        
        # الاتصال بقاعدة البيانات (جزء الاتصال لازم يكون جوا الدالة عشان نضمن القفل والفتح)
        conn_str = r'DRIVER={Microsoft Access Driver (*.mdb, *.accdb)};DBQ=E:\Python\project.accdb;'
        conn = pyodbc.connect(conn_str)
        cursor = conn.cursor()
        
        if folder == 'sales':
            cursor.execute("UPDATE Sales SET CustomerName = ?, CarModel = ?, Price = ? WHERE ID = ?", (f1, f2, f3, id))
        elif folder == 'maint':
            cursor.execute("UPDATE Maintenance SET CarPlate = ?, IssueDesc = ?, MaintenanceCost = ? WHERE ID = ?", (f1, f2, f3, id))
        
        conn.commit()
        cursor.close()
        conn.close()
            
        return "✅ تم التعديل !"
    except Exception as e:
        return f"❌ خطأ: {str(e)}"
    
@app.route('/save_customer', methods=['POST'])
def save_customer_only():
    try:
        conn = pyodbc.connect(conn_str)
        cursor = conn.cursor()
        
        # حفظ بيانات العميل (تأكد من ترتيب الأعمدة في الأكسيس)
        cursor.execute("INSERT INTO Customers (FirstName, Email, Phone, Address) VALUES (?, ?, ?, ?)", 
                       (request.form.get('f1'), request.form.get('f2'), request.form.get('f3'), request.form.get('f4')))
        
        conn.commit()
        cursor.close()
        conn.close()
        
     
        return redirect(url_for('home'))
    except Exception as e:
        return f"❌ خطأ: {str(e)}"
@app.route('/save/invoice', methods=['POST'])
def save_invoice():
    try:
        conn = pyodbc.connect(conn_str)
        cursor = conn.cursor()
        cursor.execute("INSERT INTO Invoices (Customer_ID, TotalPrice, InvDate, Emp_ID, ItemSold) VALUES (?, ?, ?, ?, ?)", 
                       (request.form.get('customer_id'), request.form.get('total_price'), request.form.get('date'), request.form.get('emp_id'), request.form.get('item_sold')))
        cursor.execute("SELECT @@IDENTITY")
        new_id = cursor.fetchone()[0]
        conn.commit(); cursor.close(); conn.close()
        return redirect(url_for('view_invoice', inv_id=new_id))
    except Exception as e:
        return f"❌ خطأ: {str(e)}"

@app.route('/invoice/view/<int:inv_id>')
def view_invoice(inv_id):
    try:
        conn = pyodbc.connect(conn_str)
        cursor = conn.cursor()
        cursor.execute("SELECT ID, Customer_ID, TotalPrice, InvDate, Emp_ID, ItemSold FROM Invoices WHERE ID = ?", (inv_id,))
        invoice = list(cursor.fetchone())
        conn.close()
        invoice[4] = EMPLOYEES.get(invoice[4], "غير معروف")
        return render_template('invoice.html', inv=invoice)
    except Exception as e:
        return f"❌ خطأ: {str(e)}"
if __name__ == '__main__':
    app.run(debug=True)