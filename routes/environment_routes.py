from flask import Blueprint
from flask import jsonify

from services.server_service import get_enterprise

environment = Blueprint(
    "environment",
    __name__
)


@environment.route("/api/environments")

def environments():

    return jsonify(

        get_enterprise()

    )