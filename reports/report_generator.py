import json


def save_report(data):

    with open(
        "report.json",
        "w"
    ) as file:

        json.dump(
            data,
            file,
            indent=4
        )
