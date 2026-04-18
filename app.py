from flask import Flask
from flasgger import Swagger
from config import Config
from extensions import db
from flask_jwt_extended import JWTManager
from utils.jwt_manager import jwt

jwt = JWTManager()

def create_app():
    app = Flask(__name__)
    app.config.from_object(Config)

    app.config["JWT_SECRET_KEY"] = "c90f77e25a226cd942e0d7b087d263d312e50fc5af4e59d30f7a0ee2d0bf2761"

    db.init_app(app)
    jwt.init_app(app)
    Swagger(app)

    @app.route('/')
    def home():
        return {"mensaje": "API funcionando"}

    from routes.curso_routes import curso_bp
    from routes.categoria_routes import categoria_bp
    from routes.auth_routes import auth_bp

    app.register_blueprint(curso_bp)
    app.register_blueprint(categoria_bp)
    app.register_blueprint(auth_bp)

    with app.app_context():
        db.create_all()

    return app


app = create_app()


if __name__ == "__main__":
    app.run(debug=True)