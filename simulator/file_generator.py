from simulator.database_catalog import DATABASES
from simulator.growth_engine import apply_daily_growth


def build_database_files():

    files = []

    databases = apply_daily_growth(DATABASES)

    for db in databases:

        # -------------------------
        # MDF
        # -------------------------

        files.append({

            "Database": db["name"],

            "Name": db["name"] + ".mdf",

            "Extension": ".mdf",

            "Type": "Database",

            "SizeGB": round(db["dataGB"], 2)

        })

        # -------------------------
        # NDF (Optional)
        # -------------------------

        if db.get("secondaryDataGB", 0) > 0:

            files.append({

                "Database": db["name"],

                "Name": db["name"] + ".ndf",

                "Extension": ".ndf",

                "Type": "SecondaryData",

                "SizeGB": round(db["secondaryDataGB"], 2)

            })

        # -------------------------
        # LDF
        # -------------------------

        files.append({

            "Database": db["name"],

            "Name": db["name"] + ".ldf",

            "Extension": ".ldf",

            "Type": "TransactionLog",

            "SizeGB": round(db["logGB"], 2)

        })

    return files