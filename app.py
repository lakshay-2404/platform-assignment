from flask import Flask
from routes.train_routes import train_blueprint
from routes.platform_routes import platform_blueprint
from routes.display_routes import display_blueprint
from database import init_db
from flask_migrate import Migrate
from models import db

app = Flask(__name__)
app.config.from_object("config.Config")

# Initialize database and migrations
init_db(app)
migrate = Migrate(app, db)

# Register blueprints
app.register_blueprint(train_blueprint, url_prefix="/api/trains")
app.register_blueprint(platform_blueprint, url_prefix="/api/platforms")
app.register_blueprint(display_blueprint, url_prefix="/api/displays")

if __name__ == "__main__":
    app.run(debug=True)
