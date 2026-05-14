from database import db

class Producto(db.Model):
    __tablename__ = "productos"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    precio = db.Column(db.Float, nullable=False)
    stock = db.Column(db.Integer, nullable=False)

    pedidos = db.relationship('Pedido', back_populates='producto', cascade="all, delete-orphan")

    def __init__(self, nombre, precio, stock):
        self.nombre = nombre
        self.precio = precio
        self.stock = stock

    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Producto.query.all()

    @staticmethod
    def get_by_id(id):
        return Producto.query.get(id)

    def update(self, nombre=None, precio=None, stock=None):
        if nombre: self.nombre = nombre
        if precio is not None: self.precio = precio
        if stock is not None: self.stock = stock
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()