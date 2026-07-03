ENTERPRISE = [

    {
        "environment": "Production",

        "servers": [

            {
                "serverName": "SQL-PROD-01",

                "displayName": "Finance Production SQL"

            },

            {
                "serverName": "SQL-PROD-02",

                "displayName": "ERP Production SQL"

            },

            {
                "serverName": "SQL-PROD-03",

                "displayName": "Reporting SQL"

            }

        ]
    },

    {
        "environment": "Test",

        "servers": [

            {
                "serverName": "SQL-TEST-01",

                "displayName": "Test SQL Server"
            },

            {
                "serverName": "SQL-TEST-02",

                "displayName": "QA SQL Server"
            }

        ]
    },

    {
        "environment": "Development",

        "servers": [

            {
                "serverName": "SQL-DEV-01",

                "displayName": "Development SQL"
            }

        ]
    }

]