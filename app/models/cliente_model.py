from database import db

class Cliente(db.Model):
    __tablename__ = "clientes"

    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    telefono = db.Column(db.String(20), nullable=True)

    pedidos = db.relationship('Pedido', back_populates='cliente', cascade="all, delete-orphan")

    def __init__(self, nombre, telefono):
        self.nombre = nombre
        self.telefono = telefono

    def save(self):
        db.session.add(self)
        db.session.commit()

    @staticmethod
    def get_all():
        return Cliente.query.all()

    @staticmethod
    def get_by_id(id):
        return Cliente.query.get(id)

    def update(self, nombre=None, telefono=None):
        if nombre: self.nombre = nombre
        if telefono: self.telefono = telefono
        db.session.commit()

    def delete(self):
        db.session.delete(self)
        db.session.commit()