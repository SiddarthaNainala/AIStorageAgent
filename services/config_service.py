import json
import os

CONFIG_PATH = os.path.join(
    os.path.dirname(os.path.dirname(__file__)),
    "config",
    "mount_config.json"
)

_config = None


def load_config():
    global _config

    if _config is None:

        with open(CONFIG_PATH, "r") as f:
            _config = json.load(f)

    return _config


def get_thresholds():
    return load_config()["Thresholds"]


def get_backup_retention():
    return load_config()["BackupRetentionDays"]


def get_monitored_mounts():
    return load_config()["MonitoredMounts"]


def get_ignore_folders():
    return load_config()["IgnoreFolders"]


def get_growth_percent():
    return load_config()["ForecastDailyGrowthPercent"]


def get_refresh_interval():
    return load_config()["RefreshInterval"]