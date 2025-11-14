import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import classification_report
import joblib

# loading dataset
data = pd.read_csv('data\\iris.csv')
print(data.head())

print(data["species"].value_counts())

data['species'] = data['species'].map({'Iris-setosa': 0, 'Iris-versicolor': 1, 'Iris-virginica': 2})

print(data["species"].value_counts())

# define features and labels
X = data[data.columns[:-1]]
y = data[data.columns[-1]]

# train, test split
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# model training
model = RandomForestClassifier()
model.fit(X_train, y_train)

# prediction
y_pred = model.predict(X_test)
print(classification_report(y_test, y_pred))

# saving model
joblib.dump(model, 'model\\iris_model.pkl')