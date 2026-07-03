from flask import Blueprint
from flask import jsonify
from flask import render_template
from flask import request

from services.dashboard_service import get_dashboard_data
from services.enterprise_service import get_enterprise

dashboard = Blueprint("dashboard", __name__)


# ==========================================================
# Dashboard Home
# ==========================================================

@dashboard.route("/")
def home():

    return render_template("dashboard.html")


# ==========================================================
# Enterprise Information
# ==========================================================

@dashboard.route("/api/enterprise")
def enterprise_api():

    return jsonify(
        get_enterprise()
    )


# ==========================================================
# Dashboard Data
# ==========================================================

@dashboard.route("/api/dashboard")
def dashboard_api():

    environment = request.args.get(

        "environment",

        "production"

    )

    server = request.args.get(

        "server",

        None

    )

    return jsonify(

        get_dashboard_data(

            environment,

            server

        )

    )