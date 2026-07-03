"""
Enterprise Database Catalog

All database definitions used by the enterprise simulator.
"""

DATABASES = [

    {
        "name": "FinanceDB",
        "dataGB": 185,
        "logGB": 28,
        "secondaryDataGB": 40,
        "tier": "Critical"
    },

    {
        "name": "ERPDB",
        "dataGB": 150,
        "logGB": 18,
        "secondaryDataGB": 20,
        "tier": "Critical"
    },

    {
        "name": "CRMDB",
        "dataGB": 95,
        "logGB": 10,
        "secondaryDataGB": 15,
        "tier": "Business"
    },

    {
        "name": "SalesDB",
        "dataGB": 120,
        "logGB": 14,
        "secondaryDataGB": 30,
        "tier": "Business"
    },

    {
        "name": "WarehouseDB",
        "dataGB": 260,
        "logGB": 36,
        "secondaryDataGB": 120,
        "tier": "Critical"
    },

    {
        "name": "InventoryDB",
        "dataGB": 82,
        "logGB": 7,
        "secondaryDataGB": 10,
        "tier": "Business"
    },

    {
        "name": "PayrollDB",
        "dataGB": 44,
        "logGB": 5,
        "secondaryDataGB": 5,
        "tier": "Business"
    },

    {
        "name": "HRDB",
        "dataGB": 38,
        "logGB": 4,
        "secondaryDataGB": 5,
        "tier": "Business"
    },

    {
        "name": "AuditDB",
        "dataGB": 72,
        "logGB": 8,
        "secondaryDataGB": 15,
        "tier": "Critical"
    },

    {
        "name": "ArchiveDB",
        "dataGB": 420,
        "logGB": 42,
        "secondaryDataGB": 200,
        "tier": "Archive"
    }

]

# -------------------------------------------------------
# Application Databases
# -------------------------------------------------------

for i in range(1, 31):

    DATABASES.append({

        "name": f"AppDB{i:02}",

        "dataGB": 8 + (i % 15),

        "logGB": 2 + (i % 5),

        "secondaryDataGB": 0,

        "tier": "Application"

    })