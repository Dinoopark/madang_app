from flask import Flask, render_template, request
import oracledb

app = Flask(__name__)

con = oracledb.connect(user="c##madang", password="madang", dsn="192.168.56.1:1521/XE")
cursor = con.cursor()

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/menu')
def menu():
    menu_id = request.args.get('menu_id')

    if menu_id == '0':
        cursor.execute("SELECT * FROM Book ORDER BY bookid")
        rows = cursor.fetchall()
        return render_template('result.html', menu_id=menu_id, my_list=[row for row in rows])
    elif menu_id == '1':
        return render_template('selectwhere.html', menu_id=menu_id)
    elif menu_id == '2':
        return render_template('insertinto.html', menu_id=menu_id)
    elif menu_id == '3':
        return render_template('deletefrom.html', menu_id=menu_id)
    elif menu_id == '4':
        con.close()
        return render_template('result.html', menu_id=menu_id)
    else:
        return render_template('result.html', menu_id=menu_id)
    
@app.route('/result')
def result():
    menu_id = request.args.get('menu_id')
    bookname = None
    rows = []

    if menu_id == '0':
        cursor.execute("SELECT * FROM Book ORDER BY bookid")
        rows = cursor.fetchall()
    elif menu_id == '1':
        bookname = request.args.get('bookname')
        select_date = "SELECT * FROM Book WHERE bookname LIKE '%" + bookname + "%'"
        print(select_date)
        cursor.execute(select_date)
        rows = cursor.fetchall()
    elif menu_id == '2':
        bookname = request.args.get('bookname')
        bookid = request.args.get('bookid')
        publisher = request.args.get('publisher')
        price = request.args.get('price')
        insert_data = "INSERT INTO Book VALUES(" + str(bookid) + ", '"+ str(bookname) + "', '" + str(publisher) + "', " + str(price) + ")"
        print(insert_data)
        cursor.execute(insert_data)
        cursor.execute("COMMIT")
        cursor.execute("SELECT * FROM Book ORDER BY bookid")
        rows = cursor.fetchall()
    elif menu_id == '3':
        bookname = request.args.get('bookname')
        delete_date = "DELETE FROM Book WHERE bookname = '" + bookname + "'"
        print(delete_date)
        cursor.execute(delete_date)
        cursor.execute("COMMIT")
        cursor.execute("SELECT * FROM Book ORDER BY bookid")
        rows = cursor.fetchall()
    elif menu_id == '4':
        con.close()
        return render_template('result.html', menu_id=menu_id)
    else:
        return render_template('result.html', menu_id=menu_id)
    
    return render_template('result.html', menu_id=menu_id, bookname=bookname, my_list=[row for row in rows])

if __name__ == '__main__':
    app.run(debug=True)