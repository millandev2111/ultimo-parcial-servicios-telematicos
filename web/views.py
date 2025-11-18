from flask import Flask, render_template
from users.controllers.user_controller import user_controller
from users.models.db import db
from products.controllers.product_controller import product_controller  # <-- NUEVO

app = Flask(__name__)  # <--- mantenemos EXACTAMENTE igual
app.config.from_object('config.Config')
db.init_app(app)

# Blueprints
app.register_blueprint(user_controller)
app.register_blueprint(product_controller)  # <-- NUEVO

# Vistas existentes
@app.route('/')
def index():
    return render_template('index.html')

@app.route('/edit/<string:id>')
def edit_user(id):
    print("id recibido", id)
    return render_template('edit.html', id=id)

# ---- NUEVAS VISTAS UI DE PRODUCTOS ----
@app.route('/products/ui')
def products_ui():
    return render_template('products.html')

@app.route('/products/edit/<int:id>')
def products_edit(id):
    return render_template('products_edit.html', id=id)

# (opcional) health
@app.route('/health')
def health():
    return {"status": "ok"}

if __name__ == '__main__':
    app.run()
