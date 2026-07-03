import json
import os
from datetime import datetime

from config import JSON_FOLDER


def write_storage_report(mounts):

    # ----------------------------------------
    # Create JSON Folder
    # ----------------------------------------

    os.makedirs(JSON_FOLDER, exist_ok=True)

    # ----------------------------------------
    # File Name
    # ----------------------------------------

    file_name = (

        "StorageReport_"

        + datetime.now().strftime("%Y%m%d_%H%M%S")

        + ".json"

    )

    file_path = os.path.join(

        JSON_FOLDER,

        file_name

    )

    # ----------------------------------------
    # Write JSON
    # ----------------------------------------

    with open(

        file_path,

        "w",

        encoding="utf-8"

    ) as f:

        json.dump(

            mounts,

            f,

            indent=4

        )

    print()

    print("=" * 60)

    print("Enterprise Storage Report Generated")

    print(file_name)

    print("=" * 60)

    return file_path