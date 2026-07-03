from datetime import datetime, timedelta
import random

from simulator.database_catalog import DATABASES
from simulator.growth_engine import apply_daily_growth
from simulator.schema_adapter import enrich_file
from simulator.placement_engine import get_backup_mount


def create_backup_file(database, backup_type, backup_date, size_gb):

    extension = ".bak"

    if backup_type == "LOG":
        extension = ".trn"

    return {

        "Database": database,

        "Name": f"{database}_{backup_type}_{backup_date.strftime('%Y%m%d_%H%M')}{extension}",

        "Extension": extension,

        "Type": "Backup",

        "SizeGB": round(size_gb, 2)

    }


def build_backup_mounts():

    mounts = {

        "SQLBACKUP_MP_1": [],

        "SQLBACKUP_MP_2": [],

        "LOGBACKUP_MP": []

    }

    today = datetime.now()

    databases = apply_daily_growth(DATABASES)

    for db in databases:

        target = get_backup_mount(db["name"])

        # =====================================================
        # FULL BACKUPS
        # Keep 10 days
        # Only 3 days become obsolete
        # =====================================================

        for day in range(10):

            backup_date = today - timedelta(days=day)

            size = db["dataGB"] * random.uniform(
                0.90,
                1.00
            )

            backup = create_backup_file(
                db["name"],
                "FULL",
                backup_date,
                size
            )

            backup = enrich_file(
                backup,
                target
            )

            mounts[target].append(backup)

        # =====================================================
        # DIFFERENTIAL
        # Keep only last 4 days
        # =====================================================

        for day in range(4):

            backup_date = today - timedelta(days=day)

            size = db["dataGB"] * random.uniform(
                0.15,
                0.30
            )

            backup = create_backup_file(
                db["name"],
                "DIFF",
                backup_date,
                size
            )

            backup = enrich_file(
                backup,
                target
            )

            mounts[target].append(backup)

        # =====================================================
        # LOG BACKUPS
        # Every 30 mins for last 24 hours
        # =====================================================

        for interval in range(48):

            backup_date = today - timedelta(minutes=30 * interval)

            size = db["logGB"] * random.uniform(
                0.02,
                0.08
            )

            backup = create_backup_file(
                db["name"],
                "LOG",
                backup_date,
                size
            )

            backup = enrich_file(
                backup,
                "LOGBACKUP_MP"
            )

            mounts["LOGBACKUP_MP"].append(
                backup
            )

    return mounts