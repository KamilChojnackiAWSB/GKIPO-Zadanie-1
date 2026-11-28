import cv2
import matplotlib.pyplot as plt

# Wczytanie lokalnego obrazu rastrowego
img = cv2.imread("obraz.jpg")
img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

# Wyświetlenie obrazu w matplotlib
plt.figure(figsize=(5, 5))
plt.imshow(img_rgb)
plt.title("Oryginał")
plt.axis("off")
plt.show()

# Zmniejszenie rozdzielczości o 50% i konwersja
h, w = img.shape[:2]
resized = cv2.resize(img, (w // 2, h // 2))
gray = cv2.cvtColor(resized, cv2.COLOR_BGR2GRAY)

# Obrót obrazu o 90 stopni
rotated = cv2.rotate(gray, cv2.ROTATE_90_CLOCKWISE)

# Wyświetlenie obrazu wynikowego
plt.figure(figsize=(5, 5))
plt.imshow(rotated, cmap="gray")
plt.title("Wynik")
plt.axis("off")
plt.show()

# Wyświetlenie macierzy obrazu w postaci tablicy liczb
print("Kształt macierzy:", rotated.shape)
print(rotated)