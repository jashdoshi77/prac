import cv2
import os
import numpy as np
from matplotlib import pyplot as plt

ppgppppath = "chest_xray/train/NORMAL"
files = os.listdir(path)
print(files[:5])
img = cv2.imread(os.path.join(path , files[0]))
print(img.shape)

plt.imshow(cv2.cvtColor(img , cv2.COLOR_BGR2RGB))
plt.title("original image")
plt.show()

gray = cv2.cvtColor(img , cv2.COLOR_BGR2GRAY)
print(gray.shape)
plt.imshow(gray , cmap="gray")
plt.title("gray image")
plt.show()

resize  = cv2.resize(gray,(150 , 150))
print(resize.shape)
plt.imshow(resize , cmap="gray")
plt.title("resized image")
plt.show()

normalized = resize / 255.0
print(normalized.min())
print(normalized.max())
plt.imshow(normalized , cmap="gray")
plt.title("normalized image")
plt.show()

reshaped = normalized.reshape(150 , 150 , 1)
print(reshaped.shape)

blur = cv2.GaussianBlur(resize , (5,5), 0)
plt.imshow(blur , cmap="gray")
plt.title("noise removal")
plt.show()

enhanced = cv2.equalizeHist(resize)
plt.imshow(enhanced , cmap="gray")
plt.title("contrast enhancement")
plt.show()

flipped = cv2.flip(resize , 1)
plt.imshow(flipped , cmap="gray")
plt.title("flipped image")r
plt.show()

matrix = cv2.getRotationMatrix2D((75,75),30 ,1 )
rotated = cv2.warpAffine(resize , matrix , (150,150))
plt.imshow(rotated , cmap="gray")
plt.title("rotated image")
plt.show()

matrix = cv2.getRotationMatrix2D((75, 75), 0, 1.2)
zoomed = cv2.warpAffine(resize, matrix, (150, 150))
plt.imshow(zoomed, cmap="gray")
plt.title("Zoomed Image")
plt.show()

matrix = np.float32([[1, 0, 15], [0, 1, 0]])
shifted = cv2.warpAffine(resize, matrix, (150, 150))
plt.imshow(shifted, cmap="gray")
plt.title("Horizontal Shift")
plt.show()

matrix = np.float32([[1, 0, 0], [0, 1, 15]])
shifted = cv2.warpAffine(resize, matrix, (150, 150))
plt.imshow(shifted, cmap="gray")
plt.title("Vertical Shift")
plt.show()

images = []
labels = []

for category in ["NORMAL", "PNEUMONIA"]:
    path = "chest_xray/train/" + category
    for file in os.listdir(path):
        img = cv2.imread(os.path.join(path, file), 0)
        if img is None:
            continue
        img = cv2.resize(img, (150, 150))
        img = img / 255.0
        images.append(img)
        labels.append(category)
images = np.array(images)
labels = np.array(labels)
images = images.reshape(-1, 150, 150, 1)
print(images.shape)
print(labels.shape)