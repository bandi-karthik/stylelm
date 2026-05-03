import cv2
import numpy as np
import torch
from torch.utils.data import DataLoader
from torchvision import datasets, transforms

TRAIN_IMAGE_DIR = "E:/Projects/shop/data/train_images/"
AUGMENTED_IMAGE_DIR = "E:/Projects/shop/data/augmented data"


def build_augmentation_pipeline():
    return transforms.Compose([
        transforms.Resize((500, 500)),
        transforms.RandomRotation(30),
        transforms.RandomCrop(450),
        transforms.RandomVerticalFlip(p=0.3),
        transforms.RandomHorizontalFlip(p=0.3),
        transforms.ToTensor(),
    ])


def save_augmented_images(dataset, output_dir):
    loader = DataLoader(dataset, batch_size=len(dataset), shuffle=False)
    image_index = 0
    for image_batch, _ in loader:
        for image_tensor in image_batch:
            image_array = image_tensor.permute(1, 2, 0).numpy()
            image_array = (image_array * 255).astype(np.uint8)
            image_array = cv2.cvtColor(image_array, cv2.COLOR_RGB2BGR)
            cv2.imwrite(f"{output_dir}/{image_index}.jpeg", image_array)
            image_index += 1


if __name__ == "__main__":
    transform = build_augmentation_pipeline()
    image_dataset = datasets.ImageFolder(TRAIN_IMAGE_DIR, transform=transform)
    save_augmented_images(image_dataset, AUGMENTED_IMAGE_DIR)
