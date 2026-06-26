import numpy as np
import pandas as pd
from sklearn.linear_model import LinearRegression

# ==========================================
# 📊 DATASET GENERATION
# ==========================================
# Setting seed for reproducible random arrays
np.random.seed(42)
X = 2 * np.random.rand(100, 1)
# True underlying relationship: y = 4 + 3x + Gaussian noise
y = 4 + 3 * X + np.random.randn(100, 1)

print(f"Generated dataset with {X.shape[0]} samples.")
print(f"Target underlying formula: y = 3.00 * X + 4.00 (plus noise)\n")


# ==========================================
# 🛠️ APPROACH 1: LINEAR REGRESSION FROM SCRATCH
# ==========================================
class CustomLinearRegression:
    def __init__(self, learning_rate=0.01, iterations=2000):
        self.lr = learning_rate
        self.iterations = iterations
        self.slope = 0.0
        self.intercept = 0.0

    def fit(self, X, y):
        n_samples = X.shape[0]
        
        # Gradient Descent loop Optimization
        for _ in range(self.iterations):
            # 1. Compute prediction hypothesis matrix
            y_predicted = (X * self.slope) + self.intercept
            
            # 2. Compute partial derivative gradients
            derivative_wrt_slope = (-2 / n_samples) * np.sum(X * (y - y_predicted))
            derivative_wrt_intercept = (-2 / n_samples) * np.sum(y - y_predicted)
            
            # 3. Update parameters simultaneously
            self.slope -= self.lr * derivative_wrt_slope
            self.intercept -= self.lr * derivative_wrt_intercept

# Train custom model
custom_model = CustomLinearRegression(learning_rate=0.05, iterations=5000)
custom_model.fit(X, y)


# ==========================================
# 🤖 APPROACH 2: SCIKIT-LEARN PRODUCTION MODEL
# ==========================================
sklearn_model = LinearRegression()
sklearn_model.fit(X, y)


# ==========================================
# 🔍 INTERCEPT & COEFFICIENT COMPARISON
# ==========================================
comparison_data = {
    "Parameter / Metric": ["Coefficient (Slope / m)", "Intercept (c)"],
    "Custom (Gradient Descent)": [float(custom_model.slope), float(custom_model.intercept)],
    "Scikit-Learn (Analytical OLS)": [float(sklearn_model.coef_[0][0]), float(sklearn_model.intercept_[0])]
}

df_comparison = pd.DataFrame(comparison_data)

# Calculate absolute numerical discrepancies
df_comparison["Absolute Difference"] = np.abs(
    df_comparison["Custom (Gradient Descent)"] - df_comparison["Scikit-Learn (Analytical OLS)"]
)

print("=== MODEL WEIGHTS SENSITIVITY COMPARISON MATRIX ===")
print(df_comparison.to_string(index=False))

print("\n💡 Conclusion Analysis:")
print("The Custom Gradient Descent approach closely matches scikit-learn's exact analytical Ordinary Least Squares (OLS) solver.")
print("Any minute difference is purely due to the chosen number of optimization training steps or the gradient descent convergence limit.")