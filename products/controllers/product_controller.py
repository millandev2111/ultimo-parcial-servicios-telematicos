from flask import Blueprint, request, jsonify, abort
from users.models.db import db
from products.models.product_model import Product

product_controller = Blueprint('product_controller', __name__)

@product_controller.route('/api/products', methods=['GET'])
def get_products():
    items = Product.query.all()
    return jsonify([p.to_dict() for p in items])

@product_controller.route('/api/products/<int:pid>', methods=['GET'])
def get_product(pid):
    p = Product.query.get_or_404(pid)
    return jsonify(p.to_dict())

@product_controller.route('/api/products', methods=['POST'])
def create_product():
    data = request.get_json(silent=True) or {}
    if not data.get('name') or data.get('price') is None:
        abort(400, description="name and price are required")
    p = Product(name=data['name'], price=int(data['price']), stock=int(data.get('stock', 0)))
    db.session.add(p)
    db.session.commit()
    return jsonify(p.to_dict()), 201

@product_controller.route('/api/products/<int:pid>', methods=['PUT'])
def update_product(pid):
    p = Product.query.get_or_404(pid)
    data = request.get_json(silent=True) or {}
    if 'name' in data and data['name'] is not None:
        p.name = data['name']
    if 'price' in data and data['price'] is not None:
        p.price = int(data['price'])
    if 'stock' in data and data['stock'] is not None:
        p.stock = int(data['stock'])
    db.session.commit()
    return jsonify(p.to_dict())

@product_controller.route('/api/products/<int:pid>', methods=['DELETE'])
def delete_product(pid):
    p = Product.query.get_or_404(pid)
    db.session.delete(p)
    db.session.commit()
    return jsonify({"deleted": pid})
