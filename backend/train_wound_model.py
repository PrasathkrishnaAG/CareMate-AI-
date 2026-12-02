"""
CareMate AI — DFU Wound Detection CNN Training Script
Dataset: DFU/Patches/Abnormal(Ulcer)  → label 1
         DFU/Patches/Normal(Healthy skin) → label 0
Model:   MobileNetV2 (Transfer Learning) fine-tuned on the DFU patch dataset
Output:  backend/dataset/wound_model.pkl  (scikit-learn-compatible pipeline)
         backend/dataset/wound_model_keras.keras  (full Keras model)
"""

import os
import sys
import json
import pickle
import ssl
import warnings
import numpy as np
from pathlib import Path

# Fix SSL certificate issue on macOS
ssl._create_default_https_context = ssl._create_unverified_context

# ── resolve paths ────────────────────────────────────────────────────────────
ROOT        = Path(__file__).resolve().parent.parent
DATASET_DIR = ROOT / "DFU" / "Patches"
ABNORMAL    = DATASET_DIR / "Abnormal(Ulcer)"
NORMAL      = DATASET_DIR / "Normal(Healthy skin)"
OUT_DIR     = ROOT / "backend" / "dataset"
OUT_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PATH_KERAS = OUT_DIR / "wound_model.keras"
MODEL_PATH_PKL   = OUT_DIR / "wound_cnn_info.pkl"

IMG_SIZE   = (128, 128)
BATCH      = 16
EPOCHS     = 15
SEED       = 42

print("=" * 60)
print("CareMate AI — Wound Detection CNN Training")
print("=" * 60)

# ── check TensorFlow ─────────────────────────────────────────────────────────
try:
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers
    from tensorflow.keras.applications import MobileNetV2
    print(f"TensorFlow version : {tf.__version__}")
except ImportError:
    print("\n[ERROR] TensorFlow not found. Installing...")
    os.system(f"{sys.executable} -m pip install tensorflow --quiet")
    import tensorflow as tf
    from tensorflow import keras
    from tensorflow.keras import layers
    from tensorflow.keras.applications import MobileNetV2

warnings.filterwarnings("ignore")
np.random.seed(SEED)
tf.random.set_seed(SEED)

# ── load images ───────────────────────────────────────────────────────────────
from PIL import Image

def load_images_from_folder(folder: Path, label: int):
    images, labels, filenames = [], [], []
    exts = {".jpg", ".jpeg", ".png", ".bmp", ".webp"}
    files = [f for f in folder.iterdir() if f.suffix.lower() in exts]
    print(f"  Loading {len(files)} images from {folder.name} ...")
    for fp in files:
        try:
            img = Image.open(fp).convert("RGB").resize(IMG_SIZE)
            arr = np.array(img, dtype=np.float32) / 255.0
            images.append(arr)
            labels.append(label)
            filenames.append(fp.name)
        except Exception:
            pass
    return images, labels, filenames

print("\n[1/5] Loading dataset ...")
ab_imgs, ab_labs, ab_fns = load_images_from_folder(ABNORMAL, 1)
no_imgs, no_labs, no_fns = load_images_from_folder(NORMAL,   0)

X = np.array(ab_imgs + no_imgs, dtype=np.float32)
y = np.array(ab_labs + no_labs, dtype=np.int32)

print(f"  Total samples : {len(X)}  (Abnormal={len(ab_imgs)}, Normal={len(no_imgs)})")

# ── train/val split ──────────────────────────────────────────────────────────
from sklearn.model_selection import train_test_split

X_train, X_val, y_train, y_val = train_test_split(
    X, y, test_size=0.20, random_state=SEED, stratify=y
)
print(f"  Train: {len(X_train)}   Validation: {len(X_val)}")

# ── data augmentation ─────────────────────────────────────────────────────────
print("\n[2/5] Building model (MobileNetV2 + custom head) ...")

data_augmentation = keras.Sequential([
    layers.RandomFlip("horizontal_and_vertical"),
    layers.RandomRotation(0.2),
    layers.RandomZoom(0.15),
    layers.RandomContrast(0.15),
], name="augmentation")

# ── model architecture ────────────────────────────────────────────────────────
base_model = MobileNetV2(
    input_shape=(IMG_SIZE[0], IMG_SIZE[1], 3),
    include_top=False,
    weights="imagenet"
)
# Unfreeze top 30 layers for fine-tuning
base_model.trainable = True
for layer in base_model.layers[:-30]:
    layer.trainable = False

inputs = keras.Input(shape=(IMG_SIZE[0], IMG_SIZE[1], 3))
x = data_augmentation(inputs)
x = base_model(x, training=False)
x = layers.GlobalAveragePooling2D()(x)
x = layers.BatchNormalization()(x)
x = layers.Dense(256, activation="relu")(x)
x = layers.Dropout(0.4)(x)
x = layers.Dense(64, activation="relu")(x)
x = layers.Dropout(0.2)(x)
outputs = layers.Dense(1, activation="sigmoid")(x)

model = keras.Model(inputs, outputs, name="DFU_Wound_Detector")

model.compile(
    optimizer=keras.optimizers.Adam(learning_rate=1e-4),
    loss="binary_crossentropy",
    metrics=["accuracy", keras.metrics.AUC(name="auc"), keras.metrics.Precision(name="precision"), keras.metrics.Recall(name="recall")]
)

model.summary()

# ── callbacks ────────────────────────────────────────────────────────────────
callbacks = [
    keras.callbacks.EarlyStopping(
        monitor="val_auc", patience=4, restore_best_weights=True, mode="max"
    ),
    keras.callbacks.ReduceLROnPlateau(
        monitor="val_loss", factor=0.5, patience=2, min_lr=1e-6
    ),
    keras.callbacks.ModelCheckpoint(
        str(MODEL_PATH_KERAS), save_best_only=True, monitor="val_auc", mode="max"
    )
]

# ── training ─────────────────────────────────────────────────────────────────
print("\n[3/5] Training ...")
history = model.fit(
    X_train, y_train,
    epochs=EPOCHS,
    batch_size=BATCH,
    validation_data=(X_val, y_val),
    callbacks=callbacks,
    verbose=1
)

# ── evaluation ───────────────────────────────────────────────────────────────
print("\n[4/5] Evaluating on validation set ...")
results = model.evaluate(X_val, y_val, verbose=0)
metric_names = model.metrics_names
metrics = dict(zip(metric_names, results))
print(f"  Val Loss      : {metrics.get('loss', 0):.4f}")
print(f"  Val Accuracy  : {metrics.get('accuracy', 0)*100:.2f}%")
print(f"  Val AUC       : {metrics.get('auc', 0):.4f}")
print(f"  Val Precision : {metrics.get('precision', 0)*100:.2f}%")
print(f"  Val Recall    : {metrics.get('recall', 0)*100:.2f}%")

# ── confusion matrix ─────────────────────────────────────────────────────────
y_prob = model.predict(X_val, verbose=0).flatten()
y_pred = (y_prob >= 0.50).astype(int)

from sklearn.metrics import confusion_matrix, classification_report
cm = confusion_matrix(y_val, y_pred)
print("\n  Confusion Matrix (rows=actual, cols=predicted):")
print(f"              Normal  Abnormal")
print(f"  Normal   :  {cm[0][0]:6d}  {cm[0][1]:6d}")
print(f"  Abnormal :  {cm[1][0]:6d}  {cm[1][1]:6d}")
print("\n  Classification Report:")
print(classification_report(y_val, y_pred, target_names=["Normal(Healthy)", "Abnormal(Ulcer)"]))

# ── save model info (for wound_vision service) ────────────────────────────────
print("\n[5/5] Saving model artifacts ...")
model_info = {
    "model_path"   : str(MODEL_PATH_KERAS),
    "img_size"     : list(IMG_SIZE),
    "classes"      : ["Normal(Healthy skin)", "Abnormal(Ulcer)"],
    "threshold"    : 0.50,
    "val_accuracy" : float(metrics.get("accuracy", 0)),
    "val_auc"      : float(metrics.get("auc", 0)),
    "val_precision": float(metrics.get("precision", 0)),
    "val_recall"   : float(metrics.get("recall", 0)),
    "trained_on"   : f"DFU Patches dataset — Abnormal(Ulcer)={len(ab_imgs)}, Normal(Healthy skin)={len(no_imgs)}",
    "architecture" : "MobileNetV2 (Transfer Learning, ImageNet weights) + custom classification head"
}

with open(MODEL_PATH_PKL, "wb") as f:
    pickle.dump(model_info, f)

# Also save as JSON for easy inspection
with open(OUT_DIR / "wound_cnn_info.json", "w") as f:
    json.dump(model_info, f, indent=2)

print(f"\n  Keras model  → {MODEL_PATH_KERAS}")
print(f"  Model info   → {MODEL_PATH_PKL}")
print(f"  Info JSON    → {OUT_DIR / 'wound_cnn_info.json'}")
print("\n✅ Training complete! Use backend/dataset/wound_model.keras in wound_vision service.")
