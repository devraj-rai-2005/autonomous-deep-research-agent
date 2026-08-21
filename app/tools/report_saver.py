from datetime import datetime
import os

os.makedirs(
    "reports",
    exist_ok=True,
)


def save_report(report):

    filename = (
        f"reports/"
        f"research_"
        f"{datetime.now().strftime('%Y%m%d_%H%M%S')}.md"
    )

    with open(
        filename,
        "w",
        encoding="utf-8"
    ) as f:

        f.write(report)

    return filename