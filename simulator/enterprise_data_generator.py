import json
import os
import random

from simulator.mount_generator import build_mounts
from simulator.backup_generator import build_backup_mounts
from simulator.mount_calculator import calculate_mount_statistics

ROOT = os.path.join(
    os.path.dirname(__file__),
    "enterprise"
)


def generate_server(server_folder):
    """
    Generates storage report for one SQL Server
    """

    mount_map = {}

    # -------------------------
    # Data + Log Mounts
    # -------------------------

    mount_map.update(build_mounts())

    # -------------------------
    # Backup Mounts
    # -------------------------

    mount_map.update(build_backup_mounts())

    report = []

    for mount_name, files in mount_map.items():

        if not files:
            continue

        mount = calculate_mount_statistics(
            mount_name,
            files
        )

        #
        # Slightly vary usage so each server
        # looks different.
        #

        factor = random.uniform(0.90, 1.12)

        mount["used"] = round(
            mount["used"] * factor,
            2
        )

        if mount["used"] > mount["capacity"]:
            mount["used"] = mount["capacity"]

        mount["free"] = round(
            mount["capacity"] - mount["used"],
            2
        )

        mount["usedPercent"] = round(
            mount["used"] /
            mount["capacity"] * 100,
            2
        )

        report.append(mount)

    os.makedirs(server_folder, exist_ok=True)

    output = os.path.join(
        server_folder,
        "storage.json"
    )

    with open(output, "w") as f:
        json.dump(report, f, indent=4)

    print(f"Generated -> {output}")


def build_enterprise_environment():

    if not os.path.exists(ROOT):
        print("Enterprise folder not found.")
        return

    for environment in os.listdir(ROOT):

        env_path = os.path.join(
            ROOT,
            environment
        )

        if not os.path.isdir(env_path):
            continue

        for server in os.listdir(env_path):

            server_path = os.path.join(
                env_path,
                server
            )

            if not os.path.isdir(server_path):
                continue

            generate_server(server_path)

    print()
    print("=" * 60)
    print("Enterprise Environment Generated")
    print("=" * 60)


if __name__ == "__main__":
    build_enterprise_environment()