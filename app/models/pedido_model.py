from database import db
from datetime import datetime

class Pedido(db.Model):
    __tablename__ = "pedidos"

    id = db.Column(db.Integer, primary_key=True)
    fecha = db.Column(db.DateTime, nullable=False, default=datetime.utcnow)
    monto = db.Column(db.Float, nullable=False)

    producto_id = db.Column(db.Integer, db.ForeignKey('productos.id'), nullable=False)
    cliente_id = db.Column(db.Integer, db.ForeignKey('clientes.id'), nullable=False)

    cliente = db.relationship('Cliente', back_populates='pedidos')
    producto = db.relationship('Producto', back_populates='pedidos')

    def __init__(self, monto, producto_id, cliente_id, fecha=None):
        self.monto = monto
        self.producto_id = producto_id
        self.cliente_id = cliente_id
        if fecha:
            self.fecha = fecha

    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Pedido.query.order_by(Pedido.fecha.desc()).all()

    @staticmethod
    def get_by_id(id):
        return Pedido.query.get(id)

    def update(self, monto=None, producto_id=None, cliente_id=None):
        if monto is not None: self.monto = monto
        if producto_id: self.producto_id = producto_id
        if cliente_id: self.cliente_id = cliente_id
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()