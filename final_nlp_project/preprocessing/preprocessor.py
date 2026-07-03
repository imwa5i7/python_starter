import re
import nltk
import pandas as pd

from nltk.corpus import stopwords
from nltk.stem import WordNetLemmatizer


class ResumePreprocessor:

    TEXT_COLUMN = "Resume_str"

    def __init__(self):

        nltk.download("stopwords", quiet=True)
        nltk.download("wordnet", quiet=True)
        nltk.download("omw-1.4", quiet=True)

        self.stop_words = set(stopwords.words("english"))
        self.lemmatizer = WordNetLemmatizer()

    def clean_text(self, text):
        """
        Clean and preprocess resume text.

        Steps:
        1. Convert to lowercase.
        2. Remove HTML tags.
        3. Remove URLs.
        4. Remove email addresses.
        5. Remove phone numbers.
        6. Preserve technical symbols (+, #, .) and numbers.
        7. Remove stop words.
        8. Lemmatize words.
        """

        if pd.isna(text):
            return ""

        # Convert to lowercase
        text = text.lower()

        # Remove HTML tags
        text = re.sub(r"<.*?>", " ", text)

        # Remove URLs
        text = re.sub(r"http\S+|www\S+", " ", text)

        # Remove email addresses
        text = re.sub(r"\S+@\S+", " ", text)

        # Remove phone numbers
        text = re.sub(r"\+?\d[\d\s()-]{7,}\d", " ", text)

        # Keep letters, digits and common programming symbols
        text = re.sub(r"[^a-zA-Z0-9+#.\s]", " ", text)

        # Remove extra whitespace
        text = re.sub(r"\s+", " ", text).strip()

        words = text.split()

        cleaned_words = []

        for word in words:

            if word in self.stop_words:
                continue

            cleaned_words.append(
                self.lemmatizer.lemmatize(word)
            )

        return " ".join(cleaned_words)

    def preprocess(self, dataframe):
        """
        Apply preprocessing to all resumes.
        """

        dataframe = dataframe.copy()

        print("\nPreprocessing resumes...")

        dataframe[self.TEXT_COLUMN] = dataframe[
            self.TEXT_COLUMN
        ].apply(self.clean_text)

        print("Preprocessing completed successfully.")

        return dataframe