from data_loader.loader import DatasetLoader
from preprocessing.preprocessor import ResumePreprocessor
from features.vectorizer import ResumeVectorizer
from exporters.exporter import DatasetExporter
from datasets.splitter import DatasetSplitter
from models.trainer import ModelTrainer
from models.evaluator import ModelEvaluator


def print_header(title):
    print("\n" + "=" * 70)
    print(title.center(70))
    print("=" * 70)


def main():

    # ----------------------------------------------------------
    # STEP 1
    # ----------------------------------------------------------

    print_header("STEP 1 - LOAD DATASET")

    loader = DatasetLoader()
    df = loader.load()

    print(f"\nDataset Shape : {df.shape}")

    # ----------------------------------------------------------
    # STEP 2
    # ----------------------------------------------------------

    print_header("STEP 2 - PREPROCESS DATASET")

    preprocessor = ResumePreprocessor()

    df = preprocessor.preprocess(df)

    print("\nSample Resume After Preprocessing:\n")
    print(df["Resume_str"].iloc[0][:300] + "...")

    # ----------------------------------------------------------
    # STEP 3
    # ----------------------------------------------------------

    print_header("STEP 3 - TF-IDF VECTORIZATION")

    vectorizer = ResumeVectorizer()

    numerical_df = vectorizer.transform(df)

    print(f"\nProcessed Dataset Shape : {numerical_df.shape}")

    # ----------------------------------------------------------
    # STEP 5
    # ----------------------------------------------------------

    print_header("STEP 5 - SAVE DATASET")

    exporter = DatasetExporter()

    exporter.save(numerical_df)

    # ----------------------------------------------------------
    # STEP 6
    # ----------------------------------------------------------

    print_header("STEP 6 - TRAIN / VALIDATION / TEST SPLIT")

    processed_df = exporter.load()

    splitter = DatasetSplitter()

    (
        X_train,
        X_validation,
        X_test,
        y_train,
        y_validation,
        y_test
    ) = splitter.split(processed_df)

    print("\nDataset Shapes")

    print(f"{'Training':<15}: {X_train.shape}")
    print(f"{'Validation':<15}: {X_validation.shape}")
    print(f"{'Test':<15}: {X_test.shape}")

    # ----------------------------------------------------------
    # STEP 7
    # ----------------------------------------------------------

    print_header("STEP 7 - TRAIN MODEL")

    trainer = ModelTrainer()

    trainer.train(
        X_train,
        y_train
    )

    validation_predictions = trainer.predict(
        X_validation
    )

    evaluator = ModelEvaluator()

    evaluator.evaluate(
        y_validation,
        validation_predictions,
        dataset_name="Validation"
    )

    # ----------------------------------------------------------
    # STEP 8
    # ----------------------------------------------------------

    print_header("STEP 8 - TEST MODEL")

    test_predictions = trainer.predict(
        X_test
    )

    # ----------------------------------------------------------
    # STEP 9
    # ----------------------------------------------------------

    print_header("STEP 9 - FINAL EVALUATION")

    evaluator.evaluate(
        y_test,
        test_predictions,
        dataset_name="Test"
    )

    print("\n" + "=" * 70)
    print("PROJECT COMPLETED SUCCESSFULLY".center(70))
    print("=" * 70)


if __name__ == "__main__":
    main()