from simulator.environment_catalog import ENVIRONMENTS
from simulator.server_catalog import SERVERS


def build_server_inventory():

    inventory = []

    for environment, servers in ENVIRONMENTS.items():

        for server in servers:

            details = SERVERS[server].copy()

            details["serverName"] = server

            inventory.append(details)

    return inventory