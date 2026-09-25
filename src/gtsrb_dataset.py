"""
Modul pendukung untuk mini project GTSRB (Traffic Sign Classification).

Diletakkan sebagai modul terpisah (bukan di dalam notebook) supaya
`DataLoader(num_workers>1)` dapat bekerja di Windows + Jupyter:
worker multiprocessing perlu meng-import kelas Dataset dari sebuah modul,
bukan dari `__main__` notebook.
"""
from pathlib import Path

import numpy as np
import pandas as pd
from PIL import Image

import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import Dataset

from torchvision import transforms, models

# ----------------------------------------------------------------------
# Konstanta umum
# ----------------------------------------------------------------------
IMAGENET_MEAN = [0.485, 0.456, 0.406]
IMAGENET_STD = [0.229, 0.224, 0.225]
NUM_CLASSES = 43


# ----------------------------------------------------------------------
# Dataset
# ----------------------------------------------------------------------
class GTSRBDataset(Dataset):
    """Dataset GTSRB untuk klasifikasi.

    Args:
        df        : DataFrame metadata (kolom Path, ClassId, Roi.X1..Roi.Y2)
        data_dir  : direktori dasar dataset
        transform : transformasi torchvision
        use_roi   : bila True, crop citra berdasarkan bounding box ROI
    """

    def __init__(self, df: pd.DataFrame, data_dir, transform=None, use_roi: bool = True):
        self.df = df.reset_index(drop=True)
        self.data_dir = Path(data_dir)
        self.transform = transform
        self.use_roi = use_roi

    def __len__(self):
        return len(self.df)

    def __getitem__(self, idx):
        row = self.df.iloc[idx]
        img = Image.open(self.data_dir / row["Path"]).convert("RGB")

        if self.use_roi:
            x1, y1 = int(row["Roi.X1"]), int(row["Roi.Y1"])
            x2, y2 = int(row["Roi.X2"]), int(row["Roi.Y2"])
            x1, y1 = max(0, x1), max(0, y1)
            x2 = min(img.width, max(x2, x1 + 1))
            y2 = min(img.height, max(y2, y1 + 1))
            img = img.crop((x1, y1, x2, y2))

        if self.transform:
            img = self.transform(img)

        return img, int(row["ClassId"])


# ----------------------------------------------------------------------
# Transformasi
# ----------------------------------------------------------------------
def build_transforms(img_size: int):
    """Mengembalikan (train_transform, eval_transform)."""
    train_transform = transforms.Compose([
        transforms.Resize((img_size, img_size)),
        transforms.RandomRotation(12),
        transforms.ColorJitter(brightness=0.3, contrast=0.3, saturation=0.2),
        transforms.RandomAffine(degrees=0, translate=(0.08, 0.08)),
        transforms.ToTensor(),
        transforms.Normalize(IMAGENET_MEAN, IMAGENET_STD),
    ])
    eval_transform = transforms.Compose([
        transforms.Resize((img_size, img_size)),
        transforms.ToTensor(),
        transforms.Normalize(IMAGENET_MEAN, IMAGENET_STD),
    ])
    return train_transform, eval_transform


# ----------------------------------------------------------------------
# Model
# ----------------------------------------------------------------------
class BaselineCNN(nn.Module):
    """CNN sederhana untuk klasifikasi 43 kelas rambu lalu lintas."""

    def __init__(self, num_classes: int = NUM_CLASSES, dropout: float = 0.4):
        super().__init__()

        def conv_block(in_ch, out_ch):
            return nn.Sequential(
                nn.Conv2d(in_ch, out_ch, kernel_size=3, padding=1),
                nn.BatchNorm2d(out_ch),
                nn.ReLU(inplace=True),
                nn.Conv2d(out_ch, out_ch, kernel_size=3, padding=1),
                nn.BatchNorm2d(out_ch),
                nn.ReLU(inplace=True),
                nn.MaxPool2d(2),
            )

        self.features = nn.Sequential(
            conv_block(3, 32),
            conv_block(32, 64),
            conv_block(64, 128),
        )
        self.gap = nn.AdaptiveAvgPool2d(1)
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Dropout(dropout),
            nn.Linear(128, 256),
            nn.ReLU(inplace=True),
            nn.Dropout(dropout),
            nn.Linear(256, num_classes),
        )

    def forward(self, x):
        x = self.features(x)
        x = self.gap(x)
        return self.classifier(x)


def build_resnet18(num_classes: int = NUM_CLASSES, freeze_backbone: bool = True):
    """ResNet18 pretrained dengan kepala klasifikasi baru."""
    model = models.resnet18(weights=models.ResNet18_Weights.IMAGENET1K_V1)
    if freeze_backbone:
        for p in model.parameters():
            p.requires_grad = False
    in_features = model.fc.in_features
    model.fc = nn.Sequential(
        nn.Dropout(0.3),
        nn.Linear(in_features, num_classes),
    )
    return model


# ----------------------------------------------------------------------
# Training / evaluasi
# ----------------------------------------------------------------------
def run_epoch(model, loader, criterion, device, optimizer=None, scaler=None, train: bool = True):
    """Menjalankan satu epoch. Bila train=True, lakukan update bobot."""
    model.train() if train else model.eval()

    running_loss, correct, total = 0.0, 0, 0
    amp_enabled = device.type == "cuda"

    torch.set_grad_enabled(train)
    for imgs, labels in loader:
        imgs, labels = imgs.to(device, non_blocking=True), labels.to(device, non_blocking=True)

        if train:
            optimizer.zero_grad(set_to_none=True)

        with torch.autocast(device_type=device.type, dtype=torch.float16, enabled=amp_enabled):
            outputs = model(imgs)
            loss = criterion(outputs, labels)

        if train:
            if amp_enabled and scaler is not None:
                scaler.scale(loss).backward()
                scaler.step(optimizer)
                scaler.update()
            else:
                loss.backward()
                optimizer.step()

        running_loss += loss.item() * imgs.size(0)
        preds = outputs.argmax(dim=1)
        correct += (preds == labels).sum().item()
        total += labels.size(0)

    return running_loss / total, correct / total


def fit(model, train_loader, val_loader, device, model_dir, epochs=10, lr=1e-3,
        weight_decay=1e-4, optimizer_name="adam", patience=4, tag="model", verbose=True):
    """Melatih model dengan early stopping & LR scheduler. Mengembalikan history."""
    import time

    criterion = nn.CrossEntropyLoss()

    if optimizer_name.lower() == "adam":
        optimizer = optim.Adam(filter(lambda p: p.requires_grad, model.parameters()),
                               lr=lr, weight_decay=weight_decay)
    else:
        optimizer = optim.SGD(filter(lambda p: p.requires_grad, model.parameters()),
                              lr=lr, momentum=0.9, weight_decay=weight_decay, nesterov=True)

    scheduler = optim.lr_scheduler.ReduceLROnPlateau(optimizer, mode="min", factor=0.5, patience=2)
    scaler = torch.amp.GradScaler(device.type, enabled=(device.type == "cuda"))

    history = {"train_loss": [], "train_acc": [], "val_loss": [], "val_acc": [], "lr": []}
    best_val_loss = float("inf")
    best_path = Path(model_dir) / f"{tag}_best.pth"
    epochs_no_improve = 0

    t0 = time.time()
    for epoch in range(1, epochs + 1):
        te0 = time.time()
        tr_loss, tr_acc = run_epoch(model, train_loader, criterion, device, optimizer, scaler, train=True)
        va_loss, va_acc = run_epoch(model, val_loader, criterion, device, train=False)
        ep_time = time.time() - te0

        current_lr = optimizer.param_groups[0]["lr"]
        scheduler.step(va_loss)

        history["train_loss"].append(tr_loss)
        history["train_acc"].append(tr_acc)
        history["val_loss"].append(va_loss)
        history["val_acc"].append(va_acc)
        history["lr"].append(current_lr)

        if verbose:
            throughput = len(train_loader.dataset) / ep_time
            print(f"[{tag}] Epoch {epoch:02d}/{epochs} | "
                  f"train_loss={tr_loss:.4f} train_acc={tr_acc:.4f} | "
                  f"val_loss={va_loss:.4f} val_acc={va_acc:.4f} | "
                  f"lr={current_lr:.2e} | {ep_time:.1f}s ({throughput:.0f} img/s)")

        if va_loss < best_val_loss:
            best_val_loss = va_loss
            epochs_no_improve = 0
            torch.save(model.state_dict(), best_path)
        else:
            epochs_no_improve += 1
            if epochs_no_improve >= patience:
                print(f"   >> Early stopping di epoch {epoch} (best val_loss={best_val_loss:.4f})")
                break

    history["best_val_loss"] = best_val_loss
    history["time_sec"] = time.time() - t0
    history["best_path"] = str(best_path)
    print(f"[{tag}] selesai dalam {history['time_sec']:.1f}s | best val_loss={best_val_loss:.4f}")
    return history
