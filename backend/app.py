from flask import Flask, request, jsonify
from flask_cors import CORS
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)
CORS(app)

# SQLite DB (replace with cloud DB later if needed)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///inventory.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# ------------------ MODEL ------------------
class Product(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(100), nullable=False)
    quantity = db.Column(db.Integer, default=0)
    price = db.Column(db.Float, default=0.0)

    def to_dict(self):
        return {
            "id": self.id,
            "name": self.name,
            "quantity": self.quantity,
            "price": self.price
        }

# ------------------ ROUTES ------------------

@app.route('/init', methods=['GET'])
def init_db():
    db.create_all()
    return {"message": "Database initialized"}

# Add product
@app.route('/product', methods=['POST'])
def add_product():
    data = request.json
    product = Product(
        name=data['name'],
        quantity=data['quantity'],
        price=data['price']
    )
    db.session.add(product)
    db.session.commit()
    return {"message": "Product added successfully"}

# Get all products
@app.route('/products', methods=['GET'])
def get_products():
    products = Product.query.all()
    return jsonify([p.to_dict() for p in products])

# Update stock
@app.route('/product/<int:id>', methods=['PUT'])
def update_product(id):
    data = request.json
    product = Product.query.get(id)

    if not product:
        return {"error": "Product not found"}

    product.quantity = data.get('quantity', product.quantity)
    product.price = data.get('price', product.price)

    db.session.commit()
    return {"message": "Product updated"}

# Delete product
@app.route('/product/<int:id>', methods=['DELETE'])
def delete_product(id):
    product = Product.query.get(id)

    if not product:
        return {"error": "Product not found"}

    db.session.delete(product)
    db.session.commit()
    return {"message": "Product deleted"}

# Low stock alert (Cloud feature concept)
@app.route('/low-stock', methods=['GET'])
def low_stock():
    products = Product.query.filter(Product.quantity < 5).all()
    return jsonify([p.to_dict() for p in products])

# ------------------ RUN ------------------
if __name__ == '__main__':
    app.run(debug=True)