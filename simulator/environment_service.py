from simulator.environment_catalog import ENVIRONMENTS


def get_environments():

    return list(ENVIRONMENTS.keys())


def get_servers(environment):

    return ENVIRONMENTS.get(environment, [])