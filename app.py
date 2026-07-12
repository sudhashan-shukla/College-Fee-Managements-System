import os
from flask import Flask, render_template
from config import Config
from extensions import db, migrate, login_manager, mail
from routes.admin_routes import admin_bp
print("Admin blueprint imported:", admin_bp)

def create_app(config_class=Config):
    app = Flask(__name__)
    app.config.from_object(config_class)

    db.init_app(app)
    migrate.init_app(app, db)
    login_manager.init_app(app)
    mail.init_app(app)

    login_manager.login_view = 'auth.login'
    login_manager.login_message_category = 'info'

    @login_manager.user_loader
    def load_user(user_id):
        from models.user import User
        return User.query.get(int(user_id))

    # Import and register blueprints
    from routes.auth_routes import auth_bp
    from routes.student_routes import student_bp
    from routes.admin_routes import admin_bp
    from routes.fee_routes import fee_bp
    from routes.payment_routes import payment_bp
    from routes.scholarship_routes import scholarship_bp
    from routes.report_routes import report_bp

    app.register_blueprint(auth_bp, url_prefix='/auth')
    app.register_blueprint(student_bp, url_prefix='/student')
    app.register_blueprint(admin_bp, url_prefix='/admin')
    app.register_blueprint(fee_bp, url_prefix='/fee')
    app.register_blueprint(payment_bp, url_prefix='/payment')
    app.register_blueprint(scholarship_bp, url_prefix='/scholarship')
    app.register_blueprint(report_bp, url_prefix='/report')

    # Homepage
    @app.route('/')
    def index():
        return render_template('index.html')

    # Error handlers
    @app.errorhandler(404)
    def not_found(e):
        return render_template('errors/404.html'), 404

    @app.errorhandler(500)
    def server_error(e):
        return render_template('errors/500.html'), 500

    return app

# Create the Flask app for Vercel
app = create_app()

# Run locally
if __name__ == "__main__":
    app.run(debug=True)