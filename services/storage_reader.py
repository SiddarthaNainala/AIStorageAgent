import json
import os

from simulator.enterprise_data_generator import build_enterprise_environment

ENTERPRISE_ROOT = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "simulator",
    "enterprise"
)


ENVIRONMENT_MAP = {
    "PROD": "production",
    "PRODUCTION": "production",

    "TEST": "test",

    "DEV": "development",
    "DEVELOPMENT": "development"
}


def read_storage(environment="PROD", server=None):

    build_enterprise_environment()

    folder = ENVIRONMENT_MAP.get(
        environment.upper(),
        "production"
    )

    env_path = os.path.join(
        ENTERPRISE_ROOT,
        folder
    )

    if not os.path.exists(env_path):

        return {
            "status": "Environment Not Found",
            "mounts": []
        }

    servers = sorted([

        d for d in os.listdir(env_path)

        if os.path.isdir(
            os.path.join(env_path, d)
        )

    ])

    if not servers:

        return {

            "status": "No Servers",

            "mounts": []

        }

    if server is None:

        server = servers[0]

    storage_file = os.path.join(

        env_path,

        server,

        "storage.json"

    )

    if not os.path.exists(storage_file):

        return {

            "status": "Storage File Missing",

            "mounts": []

        }

    with open(storage_file, "r", encoding="utf-8") as f:

        mounts = json.load(f)

    for mount in mounts:

        mount["environment"] = folder

        mount["server"] = server

    return {

        "status": "Success",

        "environment": folder,

        "server": server,

        "servers": servers,

        "mounts": mounts

    }