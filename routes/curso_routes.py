from flask import Blueprint, request, jsonify
from extensions import db 
from models.curso import Curso
from datetime import datetime
from flask_jwt_extended import jwt_required

curso_bp = Blueprint('curso', __name__, url_prefix='/api')

# =========================
# CREATE
# =========================
@curso_bp.route('/courses', methods=['POST'])
@jwt_required()
def crear_curso():
    """
    Crear curso
    ---
    tags:
      - Cursos
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            nombre:
              type: string
            descripcion:
              type: string
            categoria:
              type: integer
            precio:
              type: number
    responses:
      201:
        description: Curso creado
    """
    data = request.json

    if not data or not data.get('nombre'):
        return jsonify({"error": "El nombre es obligatorio"}), 400

    try:
        curso = Curso(
            nombre=data['nombre'],
            descripcion=data.get('descripcion'),
            categoria_id=data.get('categoria'),
            precio=data.get('precio')
        )

        db.session.add(curso)
        db.session.commit()

        return jsonify({"mensaje": "Curso creado"}), 201

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# =========================
# READ
# =========================
@curso_bp.route('/courses', methods=['GET'])
def obtener_cursos():
    """
    Obtener cursos
    ---
    tags:
      - Cursos
    parameters:
      - name: categoria
        in: query
        type: integer
        required: false
      - name: fecha_inicio
        in: query
        type: string
        required: false
      - name: fecha_fin
        in: query
        type: string
        required: false
    responses:
      200:
        description: Lista de cursos
    """
    try:
        categoria = request.args.get('categoria')
        fecha_inicio = request.args.get('fecha_inicio')
        fecha_fin = request.args.get('fecha_fin')

        query = Curso.query

        if categoria:
            try:
                categoria = int(categoria)
                query = query.filter_by(categoria_id=categoria)
            except:
                return jsonify({"error": "Categoría debe ser numérica"}), 400

        if fecha_inicio and fecha_fin:
            try:
                fecha_inicio = datetime.strptime(fecha_inicio, "%Y-%m-%d")
                fecha_fin = datetime.strptime(fecha_fin, "%Y-%m-%d")
                query = query.filter(
                    Curso.fecha_creacion.between(fecha_inicio, fecha_fin)
                )
            except:
                return jsonify({"error": "Formato de fecha inválido (YYYY-MM-DD)"}), 400

        cursos = query.all()

        resultado = [
            {
                "id": c.id,
                "nombre": c.nombre,
                "descripcion": c.descripcion,
                "categoria": c.categoria_id,
                "precio": c.precio,
                "fecha_creacion": c.fecha_creacion.strftime("%Y-%m-%d")
            }
            for c in cursos
        ]

        return jsonify(resultado), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# =========================
# UPDATE
# =========================
@curso_bp.route('/courses/<int:id>', methods=['PUT'])
@jwt_required()
def actualizar_curso(id):
    """
    Actualizar curso
    ---
    tags:
      - Cursos
    parameters:
      - name: id
        in: path
        type: integer
        required: true
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            nombre:
              type: string
            descripcion:
              type: string
            precio:
              type: number
    responses:
      200:
        description: Curso actualizado
      404:
        description: Curso no encontrado
    """
    curso = Curso.query.get_or_404(id)
    data = request.json

    if not data:
        return jsonify({"error": "No se enviaron datos"}), 400

    try:
        curso.nombre = data.get('nombre', curso.nombre)
        curso.descripcion = data.get('descripcion', curso.descripcion)
        curso.precio = data.get('precio', curso.precio)

        db.session.commit()

        return jsonify({
            "mensaje": "Curso actualizado",
            "curso": {
                "id": curso.id,
                "nombre": curso.nombre,
                "descripcion": curso.descripcion,
                "precio": curso.precio
            }
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500


# =========================
# DELETE
# =========================
@curso_bp.route('/courses/<int:id>', methods=['DELETE'])
@jwt_required()
def eliminar_curso(id):
    """
    Eliminar curso
    ---
    tags:
      - Cursos
    parameters:
      - name: id
        in: path
        type: integer
        required: true
    responses:
      200:
        description: Curso eliminado
      404:
        description: Curso no encontrado
    """
    curso = Curso.query.get_or_404(id)

    try:
        db.session.delete(curso)
        db.session.commit()

        return jsonify({
            "mensaje": "Curso eliminado",
            "id": id
        }), 200

    except Exception as e:
        return jsonify({"error": str(e)}), 500