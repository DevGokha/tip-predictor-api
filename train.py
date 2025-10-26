import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
import joblib
import seaborn as sns # Make sure to import seaborn to load the data

print("Loading data...")
# Load the "tips" dataset
df = sns.load_dataset('tips')

# 1. Prep data
X = df[['total_bill', 'size']]
y = df['tip']
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

print("Training model...")
# 2. Train the model
model = LinearRegression()
model.fit(X_train, y_train)

# 3. Save the model to a file (use joblib.dump, NOT load)
joblib.dump(model, 'tip_model.pkl') 

print("Model trained and saved successfully as tip_model.pkl")