from simulator.enterprise_generator import build_enterprise


def get_enterprise():

    return build_enterprise()


def get_server(server_name):

    enterprise = build_enterprise()

    for env in enterprise:

        for server in env["servers"]:

            if server["serverName"] == server_name:

                return server

    return None