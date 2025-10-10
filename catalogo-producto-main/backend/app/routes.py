from flask import Blueprint, request, jsonify
from .models import Producto
from . import db
import re 

productos_bp = Blueprint('productos', __name__)

@productos_bp.route('/productos', methods=['GET'])
def listar_productos():
    nombre = request.args.get('nombre')
    if nombre:
        productos = Producto.query.filter(Producto.nombre.ilike(f'%{nombre}%')).all()
    else:
        productos = Producto.query.all()
    return jsonify([{
        'id': p.id,
        'nombre': p.nombre,
        'precio': p.precio,
        'descripcion': p.descripcion
    } for p in productos])

@productos_bp.route('/productos', methods=['POST'])
def agregar_producto():
    data = request.json

 #--- VALIDACIONES ---
    if not data.get('nombre'):
        return jsonify({'error': 'El nombre es obligatorio'}), 400

    # Validar que el nombre solo tenga letras y espacios
    if not re.match(r'^[A-Za-zÁÉÍÓÚáéíóúÑñ\s]+$', data['nombre']):
        return jsonify({'error': 'El nombre solo puede contener letras y espacios'}), 400

    # Validar precio
    if 'precio' not in data:
        return jsonify({'error': 'El precio es obligatorio'}), 400
    try:
        precio = float(data['precio'])
        if precio <= 0:
            return jsonify({'error': 'El precio debe ser mayor que 0'}), 400
    except ValueError:
        return jsonify({'error': 'El precio debe ser numérico'}), 400

 #  CREAR PRODUCTO -
    nuevo = Producto(
        nombre=data['nombre'].strip(),
        precio=precio,
        descripcion=data.get('descripcion', '')
    )
    db.session.add(nuevo)
    db.session.commit()
    return jsonify({'mensaje': 'Producto agregado correctamente'}), 201

# MODIFICAR PRODUCTO

@productos_bp.route('/productos/<int:id>', methods=['PUT'])
def modificar_producto(id):
    data = request.json
    producto = Producto.query.get_or_404(id)

    # Opcional: repetir las mismas validaciones
    if not re.match(r'^[A-Za-zÁÉÍÓÚáéíóúÑñ\s]+$', data['nombre']):
        return jsonify({'error': 'El nombre solo puede contener letras y espacios'}), 400

    try:
        precio = float(data['precio'])
        if precio <= 0:
            return jsonify({'error': 'El precio debe ser mayor que 0'}), 400
    except ValueError:
        return jsonify({'error': 'El precio debe ser numérico'}), 400

    # Actualizar si todo está bien
    producto.nombre = data['nombre'].strip()
    producto.precio = precio
    producto.descripcion = data.get('descripcion', '')
    db.session.commit()
    return jsonify({'mensaje': 'Producto modificado correctamente'})

# =============================
# ELIMINAR PRODUCTO
# =============================
@productos_bp.route('/productos/<int:id>', methods=['DELETE'])
def eliminar_producto(id):
    producto = Producto.query.get_or_404(id)
    db.session.delete(producto)
    db.session.commit()
    return jsonify({'mensaje': 'Producto eliminado'})