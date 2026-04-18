from flask import Blueprint, request, jsonify
from extensions import db
from models.usuario import Usuario
from flask_jwt_extended import create_access_token
from werkzeug.security import generate_password_hash, check_password_hash

auth_bp = Blueprint('auth', __name__, url_prefix='/api')

# 🔹 REGISTER
@auth_bp.route('/register', methods=['POST'])
def register():
    """
    Registrar usuario
    ---
    tags:
      - Auth
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            email:
              type: string
            password:
              type: string
    responses:
      201:
        description: Usuario creado
    """
    data = request.get_json()

    if not data or not data.get('email') or not data.get('password'):
        return jsonify({"error": "Email y password son obligatorios"}), 400

    # verificar si ya existe
    if Usuario.query.filter_by(email=data['email']).first():
        return jsonify({"error": "El usuario ya existe"}), 400

    # hash de password
    hashed_password = generate_password_hash(data['password'])

    nuevo_usuario = Usuario(
        email=data['email'],
        password=hashed_password
    )

    db.session.add(nuevo_usuario)
    db.session.commit()

    return jsonify({"mensaje": "Usuario creado"}), 201


# 🔹 LOGIN
@auth_bp.route('/login', methods=['POST'])
def login():
    """
    Login usuario
    ---
    tags:
      - Auth
    parameters:
      - in: body
        name: body
        required: true
        schema:
          type: object
          properties:
            email:
              type: string
            password:
              type: string
    responses:
      200:
        description: Token JWT
    """
    data = request.get_json()

    user = Usuario.query.filter_by(email=data['email']).first()

    if not user or not check_password_hash(user.password, data['password']):
        return jsonify({"error": "Credenciales incorrectas"}), 401

    # crear token
    access_token = create_access_token(identity=str(user.id))


