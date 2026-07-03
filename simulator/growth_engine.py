import random

from simulator.state_manager import load_state
from simulator.state_manager import save_state


def apply_daily_growth(default_databases):

    databases = load_state(default_databases)

    updated = []

    for db in databases:

        growth = random.uniform(

            db.get("dailyGrowthMin", 0.20),

            db.get("dailyGrowthMax", 1.00)

        )

        database = db.copy()

        database["dataGB"] = round(

            database["dataGB"] *

            (1 + growth / 100),

            2

        )

        database["logGB"] = round(

            database["logGB"] *

            (1 + growth / 120),

            2

        )

        updated.append(database)

    save_state(updated)

    return updated