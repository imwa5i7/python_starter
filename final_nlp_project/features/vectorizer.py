import pandas as pd

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.preprocessing import LabelEncoder


class ResumeVectorizer:

    TEXT_COLUMN = "Resume_str"
    LABEL_COLUMN = "Category"

    def __init__(self, max_features=10000):

        self.vectorizer = TfidfVectorizer(
            max_features=max_features,
            ngram_range=(1,2)
        )

        self.encoder = LabelEncoder()

    def transform(self, dataframe):

        print("\nCreating TF-IDF features...")

        X = self.vectorizer.fit_transform(
            dataframe[self.TEXT_COLUMN]
        )

        feature_df = pd.DataFrame(
            X.toarray(),
            columns=self.vectorizer.get_feature_names_out()
        )

        print(
            f"Number of features: {feature_df.shape[1]}"
        )

        print("Encoding categories...")

        feature_df[self.LABEL_COLUMN] = self.encoder.fit_transform(
            dataframe[self.LABEL_COLUMN]
        )

        print("Done.")

        return feature_df