import pandas as pd
import numpy as np

from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.impute import SimpleImputer
from sklearn.preprocessing import StandardScaler, OneHotEncoder, OrdinalEncoder

# Import Models for Comparison
from sklearn.ensemble import RandomForestClassifier
from sklearn.linear_model import LogisticRegression
from sklearn.svm import SVC

# ==========================================
# 1. DATA LOADING & FEATURE SELECTION
# ==========================================
print("🚢 Fetching Titanic Dataset...")
url = "https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv"
raw_df = pd.read_csv(url)

# standardizing column names to match your request lower-case style
raw_df.columns = raw_df.columns.str.lower()

# Retain only the required columns
features_to_keep = ['survived', 'pclass', 'sex', 'age', 'fare', 'embarked']
df = raw_df[features_to_keep].copy()

print("\n--- Initial Missing Value Diagnostics ---")
print(df.isnull().sum())

# Separate target variable (y) and feature matrix (X)
X = df.drop(columns=['survived'])
y = df['survived']

# ==========================================
# 2, 3 & 4. BUILDING TRANSFORM PIPELINES
# ==========================================
# Define columns by transformation type
numeric_features = ['age', 'fare']
categorical_oh_features = ['embarked']
categorical_label_features = ['sex']

# Numeric Pipeline: Mean Imputation -> Standard Scaling
numeric_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='mean')),
    ('scaler', StandardScaler())
])

# One-Hot Encoding Pipeline: Mode Imputation -> One Hot Vector Vectors
oh_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('onehot', OneHotEncoder(drop='first')) # drop='first' avoids multicollinearity
])

# Label/Ordinal Encoding Pipeline: Mode Imputation -> Integer mapping
label_transformer = Pipeline(steps=[
    ('imputer', SimpleImputer(strategy='most_frequent')),
    ('ordinal', OrdinalEncoder())
])

# Combine everything into a monolithic preprocessing unit
preprocessor = ColumnTransformer(
    transformers=[
        ('num', numeric_transformer, numeric_features),
        ('oh', oh_transformer, categorical_oh_features),
        ('lbl', label_transformer, categorical_label_features)
    ],
    remainder='passthrough' # Leaves pclass untouched as it is already numeric
)

# ==========================================
# 5. TRAIN-TEST SPLIT
# ==========================================
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"\nTraining set size: {X_train.shape[0]} samples")
print(f"Testing set size: {X_test.shape[0]} samples")


# ==========================================
# 🚀 6. MODEL COMPARISON USING CROSS-VALIDATION
# ==========================================
# Define models to test
models = {
    "Logistic Regression": LogisticRegression(max_iter=1000),
    "Random Forest": RandomForestClassifier(random_state=42),
    "Support Vector Machine (SVC)": SVC()
}

print("\n--- Model Evaluation (5-Fold Cross-Validation Accuracy) ---")
best_score = 0
best_model_name = ""

for name, model in models.items():
    # Glue preprocessing steps and the ML algorithm into a unified execution framework
    clf_pipeline = Pipeline(steps=[
        ('preprocessor', preprocessor),
        ('classifier', model)
    ])
    
    # Evaluate performance safely using cross-validation on the training partition
    scores = cross_val_score(clf_pipeline, X_train, y_train, cv=5, scoring='accuracy')
    mean_score = scores.mean()
    
    print(f"{name}: Mean Accuracy = {mean_score:.4f} (± {scores.std():.4f})")
    
    if mean_score > best_score:
        best_score = mean_score
        best_model_name = name

print(f"\n🎯 Winner Model based on Cross-Validation: {best_model_name}")

# ==========================================
# 🏁 7. FINAL TEST EVALUATION
# ==========================================
# Train the winning pipeline setup on the entire training subset and evaluate on unseen data
final_pipeline = Pipeline(steps=[
    ('preprocessor', preprocessor),
    ('classifier', models[best_model_name])
])

final_pipeline.fit(X_train, y_train)
test_accuracy = final_pipeline.score(X_test, y_test)

print(f"Final Out-of-Sample Test Accuracy for {best_model_name}: {test_accuracy:.4f}")