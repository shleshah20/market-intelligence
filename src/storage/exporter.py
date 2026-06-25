import json
from pathlib import Path


class Exporter:

    @staticmethod
    def export_summary(summary, filename):

        filename = Path(filename)

        filename.parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(filename, "w") as f:
            json.dump(
                summary,
                f,
                indent=4
            )