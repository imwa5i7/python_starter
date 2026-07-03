import os
import shutil
import kagglehub
import pandas as pd


class DatasetLoader:
    DATASET_NAME = "snehaanbhawal/resume-dataset"

    def __init__(self):
        self.dataset_path = None
        self.csv_path = None
        self.dataframe = None

    def download_dataset(self):
        """Download the dataset from Kaggle Hub."""
        print("Downloading dataset...")

        self.dataset_path = kagglehub.dataset_download(self.DATASET_NAME)

        print(f"Dataset downloaded to:\n{self.dataset_path}")

    def find_csv(self):
        """Find the CSV file inside the downloaded dataset."""
        print("Searching for CSV file...")

        for root, _, files in os.walk(self.dataset_path):
            for file in files:
                if file.endswith(".csv"):
                    self.csv_path = os.path.join(root, file)
                    print(f"CSV Found:\n{self.csv_path}")
                    return

        raise FileNotFoundError("No CSV file found.")

    def copy_to_project(self):
        """Copy CSV into the current project directory."""

        destination = os.path.join(
            os.getcwd(),
            os.path.basename(self.csv_path)
        )

        if not os.path.exists(destination):
            shutil.copy2(self.csv_path, destination)
            print(f"Copied to:\n{destination}")
        else:
            print("CSV already exists in project.")

    def load_dataframe(self):
        """Load CSV into a pandas DataFrame."""

        self.dataframe = pd.read_csv(self.csv_path)

        print("\nDataset Loaded Successfully")
        print(f"Rows    : {self.dataframe.shape[0]}")
        print(f"Columns : {self.dataframe.shape[1]}")
        print(f"Column names :{print(self.dataframe.columns)}")

        return self.dataframe

    def load(self):
        """
        Complete pipeline:
        Download -> Find CSV -> Copy -> Load
        """

        self.download_dataset()
        self.find_csv()
        self.copy_to_project()

        return self.load_dataframe()