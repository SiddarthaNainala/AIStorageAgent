import random
import time
from datetime import datetime, timedelta


def _json_date(dt):

    epoch = int(dt.timestamp() * 1000)

    return f"/Date({epoch})/"


def enrich_file(file, mount_name):

    now = datetime.now()

    days_old = random.randint(0, 180)

    created = now - timedelta(days=days_old)

    modified = created + timedelta(

        days=random.randint(0, max(days_old, 1))

    )

    file["Path"] = (

        f"C:\\Mounts\\{mount_name}\\"

        + file["Name"]

    )

    file["SizeMB"] = round(

        file["SizeGB"] * 1024,

        2

    )

    file["DaysOld"] = days_old

    file["CreatedDate"] = _json_date(created)

    file["ModifiedDate"] = _json_date(modified)

    return file