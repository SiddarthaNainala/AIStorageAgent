import os
import json

ENTERPRISE_ROOT = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "simulator",
    "enterprise"
)


def get_enterprise():

    enterprise = []

    for environment in sorted(os.listdir(ENTERPRISE_ROOT)):

        env_path = os.path.join(
            ENTERPRISE_ROOT,
            environment
        )

        if not os.path.isdir(env_path):
            continue

        env = {

            "environment": environment,

            "servers": []

        }

        for server in sorted(os.listdir(env_path)):

            storage_file = os.path.join(
                env_path,
                server,
                "storage.json"
            )

            if not os.path.exists(storage_file):
                continue

            with open(storage_file, "r") as f:

                mounts = json.load(f)

            total_capacity = sum(
                m["capacity"]
                for m in mounts
            )

            total_used = sum(
                m["used"]
                for m in mounts
            )

            highest_usage = max(
                m["usedPercent"]
                for m in mounts
            )

            if highest_usage >= 90:

                status = "Critical"

            elif highest_usage >= 75:

                status = "Warning"

            else:

                status = "Healthy"

            env["servers"].append({

                "name": server,

                "status": status,

                "capacity": round(total_capacity, 2),

                "used": round(total_used, 2),

                "usedPercent": round(
                    total_used /
                    total_capacity * 100,
                    2
                )

            })

        enterprise.append(env)

    return enterprise