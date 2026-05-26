import json


STATS_FILE = "logs/stats.json"


def load_stats():

    with open(STATS_FILE, "r") as file:

        return json.load(file)


def save_stats(stats):

    with open(STATS_FILE, "w") as file:

        json.dump(stats, file, indent=4)


# =====================================
# UPDATE STATS
# =====================================

def increment_stat(stat_name):

    stats = load_stats()

    stats[stat_name] += 1

    save_stats(stats)