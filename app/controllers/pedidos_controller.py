from flask import Blueprint, request, redirect, url_for, flash
from app.models.pedido_model import Pedido
from app.models.producto_model import Producto
from app.models.cliente_model import Cliente
from app.views import pedido_view
from datetime import datetime

pedidos_bp = Blueprint('pedido', __name__, url_prefix='/pedidos')

@pedidos_bp.route('/')
def index():
    pedidos = Pedido.get_all()
    return pedido_view.list(pedidos)

@pedidos_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        monto = float(request.form['monto'])
        producto_id = int(request.form['producto_id'])
        cliente_id = int(request.form['cliente_id'])
        fecha_str = request.form['fecha']
        
        fecha = datetime.strptime(fecha_str, '%Y-%m-%dT%H:%M') if fecha_str else datetime.utcnow()
        
        nuevo_pedido = Pedido(monto, producto_id, cliente_id, fecha)
        nuevo_pedido.save()
        flash('Pedido registrado con éxito', 'success')
        return redirect(url_for('pedido.index'))
        
    return pedido_view.create(Producto.get_all(), Cliente.get_all())

@pedidos_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    pedido = Pedido.get_by_id(id)
    if request.method == 'POST':
        pedido.update(
            monto=float(request.form['monto']),
            producto_id=int(request.form['producto_id']),
            cliente_id=int(request.form['cliente_id'])
        )
        if request.form['fecha']:
            pedido.fecha = datetime.strptime(request.form['fecha'], '%Y-%m-%dT%H:%M')
        
        from database import db
        db.session.commit()
        flash('Pedido actualizado correctamente', 'info')
        return redirect(url_for('pedido.index'))
        
    return pedido_view.edit(pedido, Producto.get_all(), Cliente.get_all())

@pedidos_bp.route('/delete/<int:id>')
def delete(id):
    pedido = Pedido.get_by_id(id)
    if pedido:
        pedido.delete()
        flash('Pedido cancelado', 'danger')
    return redirect(url_for('pedido.index'))