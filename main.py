import os

CAT = (
    "Four kilos of landlord: he sleeps on the one warm chair, audits every box "
    "within 90 seconds of arrival, and has filed 3 formal complaints "
    "about the vacuum since Tuesday, all of them ignored."
)


def write_entry():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(CAT)


write_entry()
