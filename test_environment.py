import sys
import platform

print("=" * 60)
print("SYSTEM INFORMATION")
print("=" * 60)

print("Python:", sys.version)
print("Platform:", platform.platform())
print()

# Torch
print("=" * 60)
print("PYTORCH")
print("=" * 60)

import torch
import torchvision
import torchaudio

print("Torch:", torch.__version__)
print("TorchVision:", torchvision.__version__)
print("TorchAudio:", torchaudio.__version__)

print("CUDA Available:", torch.cuda.is_available())

if torch.cuda.is_available():
    print("GPU:", torch.cuda.get_device_name(0))
else:
    print("Running on CPU")

x = torch.rand(3, 3)
print("\nTensor Test")
print(x)

# OpenCV
print("\n" + "=" * 60)
print("OpenCV")
print("=" * 60)

import cv2
print("OpenCV:", cv2.__version__)

# Albumentations
print("\n" + "=" * 60)
print("Albumentations")
print("=" * 60)

import albumentations as A

transform = A.Compose([
    A.Resize(224, 224),
    A.HorizontalFlip(p=0.5)
])

print("Albumentations OK")

# timm
print("\n" + "=" * 60)
print("TIMM")
print("=" * 60)

import timm

model = timm.create_model("efficientnet_b0", pretrained=False)

print(type(model).__name__)

# NumPy
print("\n" + "=" * 60)
print("NUMPY")
print("=" * 60)

import numpy as np

arr = np.random.rand(4,4)
print(arr.shape)

# Pandas
print("\n" + "=" * 60)
print("PANDAS")
print("=" * 60)

import pandas as pd

df = pd.DataFrame(arr)

print(df.head())

# Matplotlib
print("\n" + "=" * 60)
print("MATPLOTLIB")
print("=" * 60)

import matplotlib

print(matplotlib.__version__)

# sklearn
print("\n" + "=" * 60)
print("SKLEARN")
print("=" * 60)

from sklearn.model_selection import train_test_split

print("Scikit-Learn OK")

print("\n" + "=" * 60)
print("ALL TESTS PASSED")
print("=" * 60)