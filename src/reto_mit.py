
import time
import pandas as pd

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score

df = pd.read_csv("data/customer_churn.csv")
df = df.dropna()

encoder = LabelEncoder()

for column in df.select_dtypes(include="object").columns:
    df[column] = encoder.fit_transform(df[column])

X = df.drop("Churn", axis=1)
y = df["Churn"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.30,
    random_state=42,
    stratify=y
)

architectures = [
    (8,),
    (16, 8),
    (32, 16, 8)
]

for architecture in architectures:
    model = MLPClassifier(
        hidden_layer_sizes=architecture,
        activation="relu",
        max_iter=500,
        random_state=42
    )

    start = time.time()
    model.fit(X_train, y_train)
    elapsed = time.time() - start

    predictions = model.predict(X_test)
    accuracy = accuracy_score(y_test, predictions)

    print("\nArquitectura:", architecture)
    print(f"Accuracy: {accuracy:.4f}")
    print(f"Tiempo: {elapsed:.4f} segundos")
