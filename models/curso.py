from extensions import db
from datetime import datetime

class Curso(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nombre = db.Column(db.String(100), nullable=False)
    descripcion = db.Column(db.String(255))
    categoria_id = db.Column(db.Integer, db.ForeignKey('categoria.id'))
    precio = db.Column(db.Float)
    fecha_creacion = db.Column(db.DateTime, default=datetime.utcnow)