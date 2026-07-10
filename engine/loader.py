import pandas as pd


def load_numbers4(path):
    """
    Numbers4 CSV読込
    """

    df = pd.read_csv(path)

    df["number"] = (
        df["number"]
        .astype(str)
        .str.zfill(4)
    )
    return df