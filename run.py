from flask import Flask, request, redirect, url_for
from database import db
from flask_migrate import Migrate

def create_app():
    app = Flask(__name__, template_folder="app/templates")

    app.config["SQLALCHEMY_DATABASE_URI"] = "sqlite:///techbol_inventario.db"
    app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
    app.config["SECRET_KEY"] = "techbol_secreto_2026"

    db.init_app(app)
    
    from app.controllers import clientes_controller, productos_controller, pedidos_controller

    app.register_blueprint(clientes_controller.clientes_bp)
    app.register_blueprint(productos_controller.productos_bp)
    app.register_blueprint(pedidos_controller.pedidos_bp)

    @app.context_processor
    def inject_active_path():
        def is_active(path):
            return 'active' if request.path.startswith(path) else ''
        return dict(is_active=is_active)

    @app.route('/')
    def home():
        return redirect(url_for('producto.index'))

    return app

app = create_app()
migrate = Migrate(app, db)

if __name__ == '__main__':
    with app.app_context():
        db.create_all() 
    app.run(debug=True, port=5000)