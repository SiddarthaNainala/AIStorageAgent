from copy import deepcopy
import random

from simulator.mount_generator import build_mounts


def build_server_storage(server_name):
    """
    Creates unique storage for every server.
    """

    mounts = deepcopy(build_mounts())

    for mount in mounts:

        utilization = random.uniform(0.80, 1.20)

        for file in mounts[mount]:

            file["SizeGB"] = round(
                file["SizeGB"] * utilization,
                2
            )

    return mounts