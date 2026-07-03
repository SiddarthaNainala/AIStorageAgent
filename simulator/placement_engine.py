"""
Enterprise Placement Engine

Keeps database files on fixed mount points just like a real
production SQL Server environment.
"""

PLACEMENT_MAP = {

    # DATA FILES

    "FinanceDB": "DATA_MP_1",
    "ERPDB": "DATA_MP_1",

    "CRMDB": "DATA_MP_2",
    "SalesDB": "DATA_MP_2",

    "WarehouseDB": "DATA_MP_3",
    "AnalyticsDB": "DATA_MP_3",

    "HRDB": "DATA_MP_4",
    "InventoryDB": "DATA_MP_4",

    "AuditDB": "DATA_MP_5",
    "ArchiveDB": "DATA_MP_5",

    # LOG FILES

    "FinanceDB_LOG": "LOG_MP_1",
    "ERPDB_LOG": "LOG_MP_1",
    "CRMDB_LOG": "LOG_MP_1",
    "SalesDB_LOG": "LOG_MP_1",

    "WarehouseDB_LOG": "LOG_MP_2",
    "AnalyticsDB_LOG": "LOG_MP_2",
    "HRDB_LOG": "LOG_MP_2",
    "InventoryDB_LOG": "LOG_MP_2",
    "AuditDB_LOG": "LOG_MP_2",
    "ArchiveDB_LOG": "LOG_MP_2"
}


def get_mount(file):

    database = file["Database"]

    if file["Extension"].lower() == ".ldf":

        return PLACEMENT_MAP.get(

            database + "_LOG",

            "LOG_MP_1"

        )

    return PLACEMENT_MAP.get(

        database,

        "DATA_MP_1"

    )


def get_backup_mount(database):

    if database in [

        "FinanceDB",
        "ERPDB",
        "CRMDB",
        "SalesDB",
        "WarehouseDB"

    ]:

        return "SQLBACKUP_MP_1"

    return "SQLBACKUP_MP_2"