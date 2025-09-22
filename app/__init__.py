from flask import Flask
from app.extenshions import *
from app.models import *
import os
from config import Config
from app.admin.routes import admin
from app.auth.routes import auth
from app.shop.routes import shop
from flask_login import current_user



def create_app():
    app = Flask(__name__, template_folder=os.path.abspath('templates'))
    app.config.from_object(Config)


    db.init_app(app)

    app.register_blueprint(auth)
    app.register_blueprint(shop)
    app.register_blueprint(admin,url_prefix="/admin")


    @login_manager.user_loader
    def load_user(user_id):
        return User.query.get(int(user_id))
    
    login_manager.init_app(app)
    login_manager.login_view = "auth.login"

    @app.context_processor
    def inject_user():
        return dict(current_user=current_user)
    



    with app.app_context():
        db.create_all()


    return app

