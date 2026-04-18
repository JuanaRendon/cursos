from flask import request, jsonify
from models.usuario import Usuario
from extensions import db
from flask_jwt_extended import create_access_token


# REGISTRO
def register():
    data = request.json

    if not data or not data.get('email') or not data.get('password'):
        return jsonify({"error": "Email y password son obligatorios"}), 400

    if Usuario.query.filter_by(email=data['email']).first():
        return jsonify({"error": "El usuario ya existe"}), 400

    nuevo = Usuario(
        email=data['email'],
        password=data['password']
    )

    db.session.add(nuevo)
    db.session.commit()

    return jsonify({"mensaje": "Usuario creado"}), 201


# LOGIN
def login():
    data = request.json

    if not data or not data.get('email') or not data.get('password'):
        return jsonify({"error": "Datos incompletos"}), 400

    user = Usuario.query.filter_by(email=data['email']).first()

    if not user or user.password != data['password']:
        return jsonify({"error": "Credenciales inválidas"}), 401

    token = create_access_token(identity=user.id)

    return jsonify({"token": token}), 200