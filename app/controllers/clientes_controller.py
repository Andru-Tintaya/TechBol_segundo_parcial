from flask import Blueprint, request, redirect, url_for, flash
from app.models.cliente_model import Cliente
from app.views import cliente_view

clientes_bp = Blueprint('cliente', __name__, url_prefix='/clientes')

@clientes_bp.route('/')
def index():
    clientes = Cliente.get_all()
    return cliente_view.list(clientes)

@clientes_bp.route('/create', methods=['GET', 'POST'])
def create():
    if request.method == 'POST':
        nombre = request.form['nombre']
        telefono = request.form['telefono']
        nuevo_cliente = Cliente(nombre, telefono)
        nuevo_cliente.save()
        flash('Cliente registrado exitosamente', 'success')
        return redirect(url_for('cliente.index'))
    return cliente_view.create()

@clientes_bp.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit(id):
    cliente = Cliente.get_by_id(id)
    if request.method == 'POST':
        cliente.update(nombre=request.form['nombre'], telefono=request.form['telefono'])
        flash('Cliente actualizado correctamente', 'info')
        return redirect(url_for('cliente.index'))
    return cliente_view.edit(cliente)

@clientes_bp.route('/delete/<int:id>')
def delete(id):
    cliente = Cliente.get_by_id(id)
    if cliente:
        cliente.delete()
        flash('Cliente eliminado', 'danger')
    return redirect(url_for('cliente.index'))