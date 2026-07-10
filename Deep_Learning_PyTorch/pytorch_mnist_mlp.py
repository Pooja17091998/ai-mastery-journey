import torch
import torch.nn as nn
import torch.optim as optim
import torchvision
import torchvision.transforms as transforms

# ==========================================
# 1. DATA PREPARATION & NORMALIZATION
# ==========================================
print("📥 Downloading and preparing the MNIST dataset...")

# Define how we want to transform the images as they are loaded
transform = transforms.Compose([
    transforms.ToTensor(), # Converts image to PyTorch Tensor and scales pixels to [0, 1]
    transforms.Normalize((0.5,), (0.5,)) # Normalizes the data to mean 0.5, std 0.5
])

# Load the training and testing datasets
train_dataset = torchvision.datasets.MNIST(root='./data', train=True, transform=transform, download=True)
test_dataset = torchvision.datasets.MNIST(root='./data', train=False, transform=transform, download=True)

# DataLoaders help us feed the data into the network in batches (e.g., 64 images at a time)
train_loader = torch.utils.data.DataLoader(dataset=train_dataset, batch_size=64, shuffle=True)
test_loader = torch.utils.data.DataLoader(dataset=test_dataset, batch_size=64, shuffle=False)

# ==========================================
# 2. DEFINING THE NEURAL NETWORK ARCHITECTURE
# ==========================================
class DigitClassifierMLP(nn.Module):
    def __init__(self, input_size, hidden_size, num_classes):
        super(DigitClassifierMLP, self).__init__()
        # Input layer to Hidden layer
        self.fc1 = nn.Linear(input_size, hidden_size)
        # ReLU Activation
        self.relu = nn.ReLU()
        # Hidden layer to Output layer
        self.fc2 = nn.Linear(hidden_size, num_classes)

    def forward(self, x):
        # FLATTEN the image: (batch_size, 1, 28, 28) -> (batch_size, 784)
        x = x.view(x.size(0), -1) 
        
        # Pass through the network
        out = self.fc1(x)
        out = self.relu(out)
        out = self.fc2(out)
        return out

# ==========================================
# 3. INITIALIZATION & HYPERPARAMETERS
# ==========================================
# 28x28 pixels = 784 input nodes, 128 hidden nodes, 10 output classes (digits 0-9)
model = DigitClassifierMLP(input_size=784, hidden_size=128, num_classes=10)

# Loss Function and Optimizer
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

num_epochs = 5

# ==========================================
# 4. TRAINING LOOP
# ==========================================
print("\n🚀 Beginning Neural Network Training...")
for epoch in range(num_epochs):
    model.train() # Set to training mode
    running_loss = 0.0
    
    for i, (images, labels) in enumerate(train_loader):
        # Step A: Forward pass
        outputs = model(images)
        loss = criterion(outputs, labels)
        
        # Step B: Backward pass and optimization
        optimizer.zero_grad()
        loss.backward()
        optimizer.step()
        
        running_loss += loss.item()
        
        # Print progress every 300 batches
        if (i + 1) % 300 == 0:
            avg_loss = running_loss / 300
            print(f"Epoch [{epoch+1}/{num_epochs}], Step [{i+1}/{len(train_loader)}], Loss: {avg_loss:.4f}")
            running_loss = 0.0

# ==========================================
# 5. MODEL EVALUATION
# ==========================================
print("\n📊 Evaluating Model on Test Data...")
model.eval() # Set to evaluation mode

correct = 0
total = 0

# Turn off gradient tracking to save memory and compute power
with torch.no_grad():
    for images, labels in test_loader:
        outputs = model(images)
        
        # Get the prediction (the class with the highest score)
        _, predicted = torch.max(outputs.data, 1)
        
        total += labels.size(0)
        correct += (predicted == labels).sum().item()

accuracy = 100 * correct / total
print(f"Final Classification Accuracy on 10,000 test images: {accuracy:.2f}%")