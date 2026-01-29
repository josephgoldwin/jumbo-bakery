from flask import Flask, render_template, request, redirect, url_for, flash
from flask_mysqldb import MySQL
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

mysql = MySQL(app)

@app.route('/')
def index():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM products LIMIT 3") # Featured products
    featured_products = cur.fetchall()
    cur.close()
    return render_template('index.html', featured_products=featured_products)

@app.route('/products')
def products():
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM products")
    all_products = cur.fetchall()
    cur.close()
    return render_template('products.html', products=all_products)

@app.route('/order', methods=['GET', 'POST'])
def order():
    if request.method == 'POST':
        name = request.form['name']
        email = request.form['email']
        product_id = request.form['product_id']
        quantity = int(request.form['quantity'])
        
        cur = mysql.connection.cursor()
        
        # Get product price
        cur.execute("SELECT price FROM products WHERE id = %s", (product_id,))
        product = cur.fetchone()
        if product:
            price = product['price']
            total = price * quantity
            
            # Insert Order
            cur.execute("INSERT INTO orders (customer_name, customer_email, total_amount) VALUES (%s, %s, %s)", (name, email, total))
            mysql.connection.commit()
            order_id = cur.lastrowid
            
            # Insert Order Item
            cur.execute("INSERT INTO order_items (order_id, product_id, quantity, price) VALUES (%s, %s, %s, %s)", (order_id, product_id, quantity, price))
            mysql.connection.commit()
            
            cur.close()
            flash('Order placed successfully!', 'success')
            return redirect(url_for('index'))
        else:
            cur.close()
            flash('Product not found!', 'danger')
            
    cur = mysql.connection.cursor()
    cur.execute("SELECT * FROM products")
    products = cur.fetchall()
    cur.close()
    return render_template('order.html', products=products)

if __name__ == '__main__':
    app.run(debug=True)
