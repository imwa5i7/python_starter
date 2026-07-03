from sklearn.svm import LinearSVC


class ModelTrainer:

    def __init__(self):

        self.model = LinearSVC(
            random_state=42
        )

    def train(
        self,
        X_train,
        y_train
    ):
        """
        Train the model.
        """

        print("\nTraining Logistic Regression Model...")

        self.model.fit(
            X_train,
            y_train
        )

        print("Training Completed.")

    def predict(
        self,
        X
    ):
        """
        Predict classes.
        """

        return self.model.predict(X)

    def get_model(self):
        return self.model