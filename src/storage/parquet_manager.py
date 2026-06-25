from dataclasses import asdict

import pandas as pd


class ParquetManager:

    @staticmethod
    def save(records, filename):

        df = pd.DataFrame(
            [asdict(r) for r in records]
        )

        df.to_parquet(
            filename,
            compression="snappy",
            index=False
        )

    @staticmethod
    def load(filename):

        return pd.read_parquet(filename)