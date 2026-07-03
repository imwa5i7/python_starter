import os
import pandas as pd


class DatasetExporter:

    OUTPUT_FOLDER = "output"

    FILE_NAME = "processed_dataset.xlsx"

    def __init__(self):

        os.makedirs(
            self.OUTPUT_FOLDER,
            exist_ok=True
        )

        self.file_path = os.path.join(
            self.OUTPUT_FOLDER,
            self.FILE_NAME
        )

    def save(self, dataframe):

        dataframe.to_excel(
            self.file_path,
            index=False
        )

        print(
            f"\nDataset saved to:\n{self.file_path}"
        )

    def load(self):

        print(
            "\nLoading processed dataset..."
        )

        dataframe = pd.read_excel(
            self.file_path
        )

        print(
            f"Rows : {dataframe.shape[0]}"
        )

        print(
            f"Columns : {dataframe.shape[1]}"
        )

        return dataframe