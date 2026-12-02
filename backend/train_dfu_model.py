import os
import json
import time
import random
from pathlib import Path
from PIL import Image
import numpy as np

import torch
import torch.nn as nn
from torch.utils.data import Dataset, DataLoader
import torchvision.transforms as transforms
from torchvision import models
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score, precision_recall_fscore_support, confusion_matrix, classification_report

# Set random seeds for reproducibility
SEED = 42
torch.manual_seed(SEED)
np.random.seed(SEED)
random.seed(SEED)

PROJECT_ROOT = Path(__file__).resolve().parent.parent
DFU_DIR = PROJECT_ROOT / "DFU"
PATCHES_DIR = DFU_DIR / "Patches"
ABNORMAL_DIR = PATCHES_DIR / "Abnormal(Ulcer)"
NORMAL_DIR = PATCHES_DIR / "Normal(Healthy skin)"
TESTSET_DIR = DFU_DIR / "TestSet"
OUTPUT_DIR = PROJECT_ROOT / "backend"

CLASSES = ["Normal (Healthy skin)", "Abnormal (Diabetic Ulcer)"]

class DFUDataset(Dataset):
    def __init__(self, file_paths, labels, transform=None):
        self.file_paths = file_paths
        self.labels = labels
        self.transform = transform

    def __len__(self):
        return len(self.file_paths)

    def __getitem__(self, idx):
        path = self.file_paths[idx]
        img = Image.open(path).convert("RGB")
        if self.transform:
            img = self.transform(img)
        label = self.labels[idx]
        return img, label, str(path)

def build_model(device):
    """
    Builds a transfer learning MobileNetV2 Deep CNN for Diabetic Foot Ulcer screening.
    (Aligned with Review 1 Literature Survey: Gamage et al., Shanmugam et al.)
    """
    try:
        from torchvision.models import mobilenet_v2, MobileNet_V2_Weights
        model = mobilenet_v2(weights=MobileNet_V2_Weights.DEFAULT)
        # Freeze early feature layers for fast transfer learning
        for param in model.features[:10].parameters():
            param.requires_grad = False
        in_features = model.classifier[1].in_features
        model.classifier = nn.Sequential(
            nn.Dropout(0.3),
            nn.Linear(in_features, 128),
            nn.ReLU(),
            nn.Linear(128, 2)
        )
    except Exception as e:
        print(f"Loading pretrained weights failed ({e}), building custom deep CNN...")
        class CustomDeepCNN(nn.Module):
            def __init__(self):
                super().__init__()
                self.features = nn.Sequential(
                    nn.Conv2d(3, 32, 3, padding=1),
                    nn.BatchNorm2d(32),
                    nn.ReLU(),
                    nn.MaxPool2d(2), # 112x112
                    nn.Conv2d(32, 64, 3, padding=1),
                    nn.BatchNorm2d(64),
                    nn.ReLU(),
                    nn.MaxPool2d(2), # 56x56
                    nn.Conv2d(64, 128, 3, padding=1),
                    nn.BatchNorm2d(128),
                    nn.ReLU(),
                    nn.MaxPool2d(2), # 28x28
                    nn.Conv2d(128, 256, 3, padding=1),
                    nn.BatchNorm2d(256),
                    nn.ReLU(),
                    nn.AdaptiveAvgPool2d((1, 1))
                )
                self.classifier = nn.Sequential(
                    nn.Dropout(0.4),
                    nn.Linear(256, 128),
                    nn.ReLU(),
                    nn.Linear(128, 2)
                )
            def forward(self, x):
                x = self.features(x)
                x = torch.flatten(x, 1)
                return self.classifier(x)
        model = CustomDeepCNN()

    return model.to(device)

def train_and_evaluate():
    device = torch.device("cuda" if torch.cuda.is_available() else ("mps" if torch.backends.mps.is_available() else "cpu"))
    print(f"Using device for training: {device}")

    # Gather data files
    abnormal_files = [ABNORMAL_DIR / f for f in os.listdir(ABNORMAL_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))]
    normal_files = [NORMAL_DIR / f for f in os.listdir(NORMAL_DIR) if f.lower().endswith(('.png', '.jpg', '.jpeg', '.webp'))]

    print(f"Dataset summary from {PATCHES_DIR}:")
    print(f"  - Abnormal (Ulcer) images: {len(abnormal_files)}")
    print(f"  - Normal (Healthy skin) images: {len(normal_files)}")
    print(f"  - Total patch images: {len(abnormal_files) + len(normal_files)}")

    all_paths = abnormal_files + normal_files
    all_labels = [1] * len(abnormal_files) + [0] * len(normal_files)

    # 80/20 Stratified train/test split
    train_paths, test_paths, train_labels, test_labels = train_test_split(
        all_paths, all_labels, test_size=0.20, random_state=SEED, stratify=all_labels
    )

    print(f"Training set: {len(train_paths)} images | Test set: {len(test_paths)} images")

    # Data Transforms
    train_transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.RandomHorizontalFlip(),
        transforms.RandomVerticalFlip(),
        transforms.RandomRotation(15),
        transforms.ColorJitter(brightness=0.15, contrast=0.15),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])

    test_transform = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize(mean=[0.485, 0.456, 0.406], std=[0.229, 0.224, 0.225])
    ])

    train_dataset = DFUDataset(train_paths, train_labels, transform=train_transform)
    test_dataset = DFUDataset(test_paths, test_labels, transform=test_transform)

    train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True, num_workers=0)
    test_loader = DataLoader(test_dataset, batch_size=32, shuffle=False, num_workers=0)

    model = build_model(device)
    criterion = nn.CrossEntropyLoss()
    optimizer = torch.optim.Adam(model.parameters(), lr=1e-4, weight_decay=1e-4)

    epochs = 8
    print(f"\nBeginning training for {epochs} epochs...")
    start_time = time.time()

    for epoch in range(1, epochs + 1):
        model.train()
        running_loss = 0.0
        correct = 0
        total = 0

        for images, labels, _ in train_loader:
            images, labels = images.to(device), labels.to(device)
            optimizer.zero_grad()
            outputs = model(images)
            loss = criterion(outputs, labels)
            loss.backward()
            optimizer.step()

            running_loss += loss.item() * images.size(0)
            _, predicted = torch.max(outputs, 1)
            total += labels.size(0)
            correct += (predicted == labels).sum().item()

        epoch_loss = running_loss / total
        epoch_acc = (correct / total) * 100.0
        print(f"Epoch [{epoch}/{epochs}] - Loss: {epoch_loss:.4f} - Train Acc: {epoch_acc:.2f}%")

    train_duration = time.time() - start_time
    print(f"Training completed in {train_duration:.1f} seconds.")

    # Evaluation on Test Set
    print("\nEvaluating model on unseen 20% Test Set...")
    model.eval()
    y_true = []
    y_pred = []
    y_prob = []

    with torch.no_grad():
        for images, labels, _ in test_loader:
            images = images.to(device)
            outputs = model(images)
            probs = torch.softmax(outputs, dim=1)
            _, predicted = torch.max(outputs, 1)

            y_true.extend(labels.tolist())
            y_pred.extend(predicted.cpu().tolist())
            y_prob.extend(probs.cpu().tolist())

    accuracy = accuracy_score(y_true, y_pred) * 100.0
    precision, recall, f1, _ = precision_recall_fscore_support(y_true, y_pred, average='binary')
    cm = confusion_matrix(y_true, y_pred).tolist()

    print("=" * 60)
    print("           DFU MODEL EVALUATION RESULTS")
    print("=" * 60)
    print(f"Test Accuracy: {accuracy:.2f}%")
    print(f"Precision:     {precision * 100.0:.2f}%")
    print(f"Recall:        {recall * 100.0:.2f}%")
    print(f"F1-Score:      {f1 * 100.0:.2f}%")
    print("\nConfusion Matrix (Rows: Actual, Cols: Predicted):")
    print(f"  Normal (TN): {cm[0][0]} | False Abnormal (FP): {cm[0][1]}")
    print(f"  False Normal (FN): {cm[1][0]} | Abnormal Ulcer (TP): {cm[1][1]}")
    print("\nClassification Report:")
    print(classification_report(y_true, y_pred, target_names=CLASSES))
    print("=" * 60)

    # Save trained model weights
    save_path = OUTPUT_DIR / "dfu_model.pth"
    torch.save({
        'model_state_dict': model.state_dict(),
        'classes': CLASSES,
        'accuracy': accuracy,
        'precision': precision,
        'recall': recall,
        'f1': f1,
        'cm': cm
    }, save_path)
    print(f"\nTrained model weights saved to: {save_path}")

    # Save metrics JSON for viva defense and project reports
    metrics = {
        "model_architecture": "MobileNetV2 Transfer Learning / Deep CNN",
        "dataset_name": "DFU Diabetic Foot Ulcer Benchmark (Patches)",
        "train_samples": len(train_paths),
        "test_samples": len(test_paths),
        "classes": CLASSES,
        "test_accuracy_percent": round(accuracy, 2),
        "precision_percent": round(precision * 100, 2),
        "recall_percent": round(recall * 100, 2),
        "f1_score_percent": round(f1 * 100, 2),
        "confusion_matrix": {
            "true_negatives_normal": cm[0][0],
            "false_positives": cm[0][1],
            "false_negatives": cm[1][0],
            "true_positives_ulcer": cm[1][1]
        },
        "trained_at": time.strftime("%Y-%m-%d %H:%M:%S")
    }

    metrics_path = OUTPUT_DIR / "dfu_metrics.json"
    with open(metrics_path, "w") as f:
        json.dump(metrics, f, indent=2)
    print(f"Metrics report exported to: {metrics_path}")

    # Build reference search gallery from representative patches for similarity retrieval
    print("\nIndexing reference patches for similarity retrieval in screening API...")
    gallery_items = []
    # Pick 10 representative abnormal and 10 normal patches
    sample_abnormal = random.sample(abnormal_files, min(15, len(abnormal_files)))
    sample_normal = random.sample(normal_files, min(15, len(normal_files)))

    for p in sample_abnormal + sample_normal:
        rel_path = str(p.relative_to(PROJECT_ROOT))
        is_ulcer = "Abnormal" in str(p)
        gallery_items.append({
            "filePath": rel_path,
            "filename": p.name,
            "category": "Abnormal (Diabetic Ulcer)" if is_ulcer else "Normal (Healthy Skin)",
            "urgencyLevel": "High" if is_ulcer else "Low",
            "clinicalNotes": "Visible dermal break / tissue inflammation characteristic of DFU." if is_ulcer else "Intact epidermal stratum with uniform skin pigmentation.",
            "recommendedActions": "Apply sterile non-adherent dressing, avoid weight-bearing, consult diabetologist." if is_ulcer else "Maintain daily moisturizing and routine foot self-inspection."
        })

    gallery_path = OUTPUT_DIR / "dfu_reference_gallery.json"
    with open(gallery_path, "w") as f:
        json.dump(gallery_items, f, indent=2)
    print(f"Indexed {len(gallery_items)} reference samples in {gallery_path}")

    print("\nTraining and indexing successfully completed!")

if __name__ == "__main__":
    train_and_evaluate()
