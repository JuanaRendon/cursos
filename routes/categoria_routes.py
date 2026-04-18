from flask import Blueprint, request, jsonify
from extensions import db
from models.categoria import Categoria

categoria_bp = Blueprint('categorias', __name__, url_prefix='/api')


# =========================
# CREATE
# =========================
@categoria_bp.route('/categorias', methods=['POST'])
def crear_categoria():
    """
    Crear categoría
    ---
    tags:
      - Categorías
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            nombre:
              type: string
              example: Programación
    responses:
      201:
        description: Categoría creada
    """
    data = request.json

    if not data or not data.get('nombre'):
        return jsonify({"error": "Nombre es obligatorio"}), 400

    try:
        nueva = Categoria(nombre=data['nombre'])

        db.session.add(nueva)
        db.session.commit()

        # respuesta mejorada
        return jsonify({
            "id": nueva.id,
            "nombre": nueva.nombre
        }), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# =========================
# READ
# =========================
@categoria_bp.route('/categorias', methods=['GET'])
def obtener_categorias():
    """
    Obtener categorías
    ---
    tags:
      - Categorías
    responses:
      200:
        description: Lista de categorías
    """
    try:
        categorias = Categoria.query.all()

        # 🔥 lista optimizada
        resultado = [
            {
                "id": c.id,
                "nombre": c.nombre
            }
            for c in categorias
        ]

        return jsonify(resultado), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500