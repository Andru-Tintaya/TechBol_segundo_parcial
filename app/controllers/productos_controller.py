from flask import Blueprint, request, redirect, url_for, flash
from app.models.producto_model import Producto
from app.views import producto_view

productos_bp = Blueprint('producto', __name__, url_prefix='/productos')

@productos_bp.route('/')
def index():
    productos = Producto.get_all()
    return producto_view.list(productos)

@productos_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        nombre = request.form['nombre']
        precio = float(request.form['precio'])
        stock = int(request.form['stock'])
        nuevo_prod = Producto(nombre, precio, stock)
        nuevo_prod.save()
        flash('Producto agregado al inventario', 'success')
        return redirect(url_for('producto.index'))
    return producto_view.create()

@productos_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    producto = Producto.get_by_id(id)
    if request.method == 'POST':
        producto.update(
            nombre=request.form['nombre'],
            precio=float(request.form['precio']),
            stock=int(request.form['stock'])
        )
        flash('Producto modificado correctamente', 'info')
        return redirect(url_for('producto.index'))
    return producto_view.edit(producto)

@productos_bp.route('/delete/<int:id>')
def delete(id):
    producto = Producto.get_by_id(id)
    if producto:
        producto.delete()
        flash('Producto removido del catálogo', 'danger')
    return redirect(url_for('producto.index'))