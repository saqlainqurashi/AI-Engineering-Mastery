from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.tree import DecisionTreeClassifier
from sklearn.metrics import accuracy_score

# Load dataset
X, y = load_iris(return_X_y=True)

# Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.7, random_state=42,
    stratify=y
)

# Initialize model
model = DecisionTreeClassifier(random_state=42)

# Training
model.fit(X_train, y_train)

# Inference
predictions = model.predict(X_test)

# Evaluation
print("Accuracy:", accuracy_score(y_test, predictions))
print("Training accuracy:", model.score(X_train, y_train))