from flask import render_template

def list(pedidos):
    return render_template("pedidos/index.html", pedidos=pedidos)

def create(productos, clientes):
    return render_template("pedidos/create.html", productos=productos, clientes=clientes)

def edit(pedido, productos, clientes):
    return render_template("pedidos/edit.html", pedido=pedido, productos=productos, clientes=clientes)