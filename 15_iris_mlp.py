
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neural_network import MLPClassifier
from sklearn.metrics import accuracy_score, confusion_matrix, classification_report

# 1. Doc du lieu
df = pd.read_csv("data/iris.csv")
X = df.iloc[:, :4].to_numpy()
y = df["nhan"].to_numpy()

# 2. Chia du lieu
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.3,
    random_state=42, stratify=y
)

# 3. Chuan hoa du lieu
sc = StandardScaler()
X_train = sc.fit_transform(X_train)
X_test = sc.transform(X_test)

# 4. Xay dung mang noron MLP
mlp = MLPClassifier(
    hidden_layer_sizes=(16, 8),
    max_iter=2000,
    random_state=0
)

# 5. Huan luyen
mlp.fit(X_train, y_train)

# 6. Du doan
pred = mlp.predict(X_test)

# 7. Danh gia
print("MLP Accuracy:", round(accuracy_score(y_test, pred), 3))

print("\nConfusion Matrix:")
print(confusion_matrix(y_test, pred))

print("\nClassification Report:")
print(classification_report(y_test, pred))
