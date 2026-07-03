import random

SCENARIOS = {

    "HEALTHY": {

        "mountUsage": (30, 60),

        "oldBackups": 0,

        "largeLogs": 1,

        "growthFactor": 1.0

    },

    "WARNING": {

        "mountUsage": (65, 82),

        "oldBackups": 30,

        "largeLogs": 6,

        "growthFactor": 1.3

    },

    "CRITICAL": {

        "mountUsage": (85, 98),

        "oldBackups": 120,

        "largeLogs": 15,

        "growthFactor": 1.8

    },

    "DISASTER": {

        "mountUsage": (95, 100),

        "oldBackups": 250,

        "largeLogs": 30,

        "growthFactor": 2.5

    }

}

CURRENT_SCENARIO = "CRITICAL"


def get_scenario():

    return SCENARIOS[CURRENT_SCENARIO]


def random_mount_usage():

    scenario = get_scenario()

    return random.randint(

        scenario["mountUsage"][0],

        scenario["mountUsage"][1]

    )


def growth_multiplier():

    return get_scenario()["growthFactor"]


def old_backup_count():

    return get_scenario()["oldBackups"]


def large_log_count():

    return get_scenario()["largeLogs"]