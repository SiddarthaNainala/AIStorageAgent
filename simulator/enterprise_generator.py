from simulator.environment_catalog import ENVIRONMENTS
from simulator.server_catalog import SERVERS


def build_enterprise():

    enterprise = []

    for environment, servers in ENVIRONMENTS.items():

        env = {

            "environment": environment,

            "servers": []

        }

        for server in servers:

            info = SERVERS[server].copy()

            info["serverName"] = server

            info["mounts"] = []

            env["servers"].append(info)

        enterprise.append(env)

    return enterprise