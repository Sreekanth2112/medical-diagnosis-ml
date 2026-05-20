import tkinter as tk
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score

# Load dataset
data = pd.read_csv("diabetes.csv")

# Prepare data
X = data.drop("Outcome", axis=1)
y = data["Outcome"]

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# Train model
model = LogisticRegression(max_iter=1000)
model.fit(X_train, y_train)

# Prediction Function
def predict_diabetes():

    try:
        values = []

        for entry in entries:
            values.append(float(entry.get()))

        # Predict input
        prediction = model.predict([values])

        # Accuracy
        test_predictions = model.predict(X_test)
        accuracy = accuracy_score(y_test, test_predictions)

        # Result
        if prediction[0] == 1:

            result_label.config(
                text=f"Result: Diabetic\nAccuracy: {accuracy*100:.2f}%",
                fg="red"
            )

        else:

            result_label.config(
                text=f"Result: Not Diabetic\nAccuracy: {accuracy*100:.2f}%",
                fg="green"
            )

    except:

        result_label.config(
            text="Please enter valid numbers!",
            fg="orange"
        )

# Main Window
root = tk.Tk()

root.title("Diabetes Prediction System")
root.geometry("700x550")
root.configure(bg="#e6f2ff")

# Heading
heading = tk.Label(
    root,
    text="Diabetes Prediction System",
    font=("Arial", 24, "bold"),
    bg="#e6f2ff",
    fg="blue"
)

heading.grid(row=0, column=0, columnspan=3, pady=20)

# Fields and examples
fields = [
    ("Pregnancies", "2"),
    ("Glucose", "120"),
    ("BloodPressure", "70"),
    ("SkinThickness", "20"),
    ("Insulin", "80"),
    ("BMI", "25.5"),
    ("DiabetesPedigreeFunction", "0.5"),
    ("Age", "30")
]

entries = []

# Create labels and entry boxes
for i, (field, example) in enumerate(fields):

    # Label
    label = tk.Label(
        root,
        text=field,
        font=("Arial", 12, "bold"),
        bg="#e6f2ff",
        width=25,
        anchor="w"
    )

    label.grid(row=i+1, column=0, padx=20, pady=10, sticky="w")

    # Entry Box
    entry = tk.Entry(
        root,
        font=("Arial", 12),
        width=25
    )

    entry.grid(row=i+1, column=1, padx=10)

    # Example Text
    example_label = tk.Label(
        root,
        text=f"Example: {example}",
        font=("Arial", 10),
        fg="gray",
        bg="#e6f2ff"
    )

    example_label.grid(row=i+1, column=2, padx=10, sticky="w")

    entries.append(entry)

# Predict Button
predict_button = tk.Button(
    root,
    text="Predict",
    font=("Arial", 14, "bold"),
    bg="blue",
    fg="white",
    padx=20,
    pady=10,
    command=predict_diabetes
)

predict_button.grid(row=10, column=0, columnspan=3, pady=25)

# Result Label
result_label = tk.Label(
    root,
    text="",
    font=("Arial", 18, "bold"),
    bg="#e6f2ff"
)

result_label.grid(row=11, column=0, columnspan=3)

# Run Application
root.mainloop()