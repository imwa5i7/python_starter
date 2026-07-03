from sklearn.model_selection import train_test_split


class DatasetSplitter:

    LABEL_COLUMN = "Category"

    def split(
        self,
        dataframe,
        train_size=0.70,
        validation_size=0.15,
        test_size=0.15,
        random_state=42
    ):
        """
        Split the dataset into
        Training
        Validation
        Test
        """

        # -----------------------
        # Features and Labels
        # -----------------------

        X = dataframe.drop(
            self.LABEL_COLUMN,
            axis=1
        )

        y = dataframe[self.LABEL_COLUMN]

        # -----------------------
        # First Split
        # 70% Train
        # 30% Remaining
        # -----------------------

        X_train, X_remaining, y_train, y_remaining = train_test_split(
            X,
            y,
            train_size=train_size,
            random_state=random_state,
            stratify=y
        )

        # -----------------------
        # Second Split
        # Remaining 30%
        # into
        # 15% Validation
        # 15% Test
        # -----------------------

        validation_ratio = validation_size / (
            validation_size + test_size
        )

        X_validation, X_test, y_validation, y_test = train_test_split(
            X_remaining,
            y_remaining,
            train_size=validation_ratio,
            random_state=random_state,
            stratify=y_remaining
        )

        # -----------------------
        # Print Information
        # -----------------------

        print("\nDataset Split Completed")

        print(f"Training Samples   : {len(X_train)}")
        print(f"Validation Samples : {len(X_validation)}")
        print(f"Test Samples       : {len(X_test)}")

        return (
            X_train,
            X_validation,
            X_test,
            y_train,
            y_validation,
            y_test
        )