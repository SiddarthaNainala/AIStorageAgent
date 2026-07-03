from flask import Flask

from routes.dashboard_routes import dashboard
from routes.environment_routes import environment

app = Flask(__name__)

# Register Dashboard Routes
app.register_blueprint(dashboard)

# Register Environment Routes
app.register_blueprint(environment)


if __name__ == "__main__":

    app.run(

        debug=True,

        host="0.0.0.0",

        port=5000

    )