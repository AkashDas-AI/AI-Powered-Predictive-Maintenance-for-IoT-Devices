from src.generate_data import generate_dataset
from src.train import train_model
from src.predict import load_model, predict_failure

def main():
    print("Step 1: Generating dataset...")
    generate_dataset()

    print("Step 2: Training model...")
    model, _, _ = train_model()

    print("Step 3: Running sample prediction...")
    model = load_model()
    result = predict_failure(model, 85, 3.5, 16)

    print("Prediction Result:", result)

if __name__ == "__main__":
    main()
