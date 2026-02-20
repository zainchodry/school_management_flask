from flask import Flask
from config import Config
from app.extensions import db, login_manager, migrate
from app.models import User
from flask_login import current_user

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)

    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = 'info'

    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    @app.context_processor
    def inject_user():
        return dict(current_user=current_user)

    from app.routes.auth_routes import auth_bp
    from app.routes.core_routes import core_bp
    from app.routes.fee_routes import fee_bp

    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(core_bp, url_prefix='/')
    app.register_blueprint(fee_bp, url_prefix='/fees')

    return app
