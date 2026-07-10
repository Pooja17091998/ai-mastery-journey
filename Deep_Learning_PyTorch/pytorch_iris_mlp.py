import torch
import torch.nn as nn
import torch.optim as optim
from sklearn.datasets import load_iris
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

# ==========================================
# 1. DATA PREPARATION & TENSOR CONVERSION
# ==========================================
print("🌸 Loading and Preprocessing Iris Dataset...")
iris = load_iris()
X = iris.data
y = iris.target

# Split into 80% training and 20% testing
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Standardize the features (Neural Networks are highly sensitive to unscaled data)
scaler = StandardScaler()
X_train = scaler.fit_transform(X_train)
X_test = scaler.transform(X_test)

# Convert NumPy arrays to PyTorch Tensors
# Features -> FloatTensors | Targets -> LongTensors (Required for CrossEntropy)
X_train_tensor = torch.FloatTensor(X_train)
X_test_tensor = torch.FloatTensor(X_test)
y_train_tensor = torch.LongTensor(y_train)
y_test_tensor = torch.LongTensor(y_test)


# ==========================================
# 2. DEFINING THE NEURAL NETWORK ARCHITECTURE
# ==========================================
class IrisMLP(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim):
        super(IrisMLP, self).__init__()
        # Define the layers
        self.hidden_layer = nn.Linear(input_dim, hidden_dim)
        self.relu = nn.ReLU()
        self.output_layer = nn.Linear(hidden_dim, output_dim)

    def forward(self, x):
        # Manually define how data flows through the network
        out = self.hidden_layer(x)
        out = self.relu(out)
        out = self.output_layer(out)
        # Note: We do NOT apply Softmax here because nn.CrossEntropyLoss applies it automatically
        return out


# ==========================================
# 3. INITIALIZATION & HYPERPARAMETERS
# ==========================================
# 4 features in, 16 hidden nodes, 3 output classes
model = IrisMLP(input_dim=4, hidden_dim=16, output_dim=3)

# Define the Loss Function and Optimizer
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.01)

epochs = 100

# ==========================================
# 4. TRAINING LOOP
# ==========================================
print("\n🚀 Beginning Neural Network Training...")
for epoch in range(epochs):
    # Set model to training mode
    model.train()
    
    # Forward pass: Compute predictions
    predictions = model(X_train_tensor)
    
    # Compute the loss
    loss = criterion(predictions, y_train_tensor)
    
    # Backward pass and optimization
    optimizer.zero_grad() # Clear gradients from previous step
    loss.backward()       # Compute new gradients via backpropagation
    optimizer.step()      # Update model weights
    
    # Print progress every 10 epochs
    if (epoch + 1) % 10 == 0:
        print(f"Epoch [{epoch + 1}/{epochs}] | Loss: {loss.item():.4f}")


# ==========================================
# 5. MODEL EVALUATION
# ==========================================
print("\n📊 Evaluating Model on Test Data...")
# Set model to evaluation mode (disables things like dropout if they were used)
model.eval()

# Use torch.no_grad() to save memory and skip gradient tracking for evaluation
with torch.no_grad():
    test_predictions = model(X_test_tensor)
    
    # Get the index of the highest probability prediction
    _, predicted_classes = torch.max(test_predictions, 1)
    
    # Calculate accuracy
    correct_predictions = (predicted_classes == y_test_tensor).sum().item()
    total_samples = y_test_tensor.size(0)
    accuracy = (correct_predictions / total_samples) * 100

print(f"Final Classification Accuracy: {accuracy:.2f}%")