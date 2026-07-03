from simulator.file_generator import build_database_files
from simulator.schema_adapter import enrich_file
from simulator.placement_engine import get_mount


def build_mounts():

    mounts = {

        "DATA_MP_1": [],
        "DATA_MP_2": [],
        "DATA_MP_3": [],
        "DATA_MP_4": [],
        "DATA_MP_5": [],

        "LOG_MP_1": [],
        "LOG_MP_2": []

    }

    files = build_database_files()

    for file in files:

        target = get_mount(file)

        file = enrich_file(

            file,

            target

        )

        mounts[target].append(file)

    return mounts