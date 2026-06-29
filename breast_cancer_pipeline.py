import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.datasets import load_breast_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, confusion_matrix, roc_curve, auc

# Configure plot styling
sns.set_theme(style="whitegrid")

# ==========================================
# 1. DATA LOADING & PREPROCESSING
# ==========================================
print("🔬 Loading Breast Cancer Dataset...")
data = load_breast_cancer()
X = data.data
y = data.target
target_names = data.target_names  # ['malignant' (0), 'benign' (1)]

# Train-Test Split (80% Train, 20% Test) to prevent data leakage
# stratify=y ensures the 80/20 split maintains the same ratio of malignant/benign cases
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y
)

print(f"Data split complete: {X_train.shape[0]} training samples, {X_test.shape[0]} testing samples.")

# ==========================================
# 2. FEATURE SCALING
# ==========================================
# Logistic Regression requires scaled features to prevent magnitude bias
scaler = StandardScaler()

# Fit the scaler ONLY on the training data, then transform both sets
X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_test)

print("⚖️ Feature scaling applied successfully.")


# ==========================================
# 3. MODEL TRAINING
# ==========================================
print("🤖 Training Logistic Regression Model...")
model = LogisticRegression(random_state=42)
model.fit(X_train_scaled, y_train)

# Generate exact predictions and prediction probabilities for the test set
y_pred = model.predict(X_test_scaled)
y_prob = model.predict_proba(X_test_scaled)[:, 1] # Probabilities for the positive class (1)


# ==========================================
# 4. MODEL EVALUATION & DELIVERABLES
# ==========================================
print("\n=== 📊 CLASSIFICATION REPORT ===")
# Note: Class 0 is 'malignant', Class 1 is 'benign'
print(classification_report(y_test, y_pred, target_names=target_names))

print("🎨 Generating Visualizations...")

# --- DELIVERABLE A: CONFUSION MATRIX ---
cm = confusion_matrix(y_test, y_pred)
plt.figure(figsize=(6, 5))
sns.heatmap(cm, annot=True, fmt='d', cmap='Blues', xticklabels=target_names, yticklabels=target_names)
plt.title('Confusion Matrix: Breast Cancer Classification')
plt.ylabel('Actual Diagnosis')
plt.xlabel('Predicted Diagnosis')
plt.tight_layout()
plt.savefig('breast_cancer_confusion_matrix.png', dpi=300)
plt.close()
print(" -> Saved 'breast_cancer_confusion_matrix.png'")

# --- DELIVERABLE B: ROC CURVE & AUC ---
fpr, tpr, thresholds = roc_curve(y_test, y_prob)
roc_auc = auc(fpr, tpr)

plt.figure(figsize=(7, 5))
plt.plot(fpr, tpr, color='darkorange', lw=2, label=f'ROC curve (AUC = {roc_auc:.4f})')
plt.plot([0, 1], [0, 1], color='navy', lw=2, linestyle='--', label='Random Guess')
plt.xlim([0.0, 1.0])
plt.ylim([0.0, 1.05])
plt.xlabel('False Positive Rate')
plt.ylabel('True Positive Rate (Recall)')
plt.title('Receiver Operating Characteristic (ROC) Curve')
plt.legend(loc="lower right")
plt.tight_layout()
plt.savefig('breast_cancer_roc_curve.png', dpi=300)
plt.close()
print(" -> Saved 'breast_cancer_roc_curve.png'")

print("\n✅ Pipeline execution complete!")