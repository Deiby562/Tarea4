import cv2
import numpy as np
import matplotlib.pyplot as plt

def mostrar_imagenes(original, transformada, titulo1="Original", titulo2="Transformada"):
    plt.figure(figsize=(10,5))
    plt.subplot(1,2,1)
    plt.imshow(original, cmap='gray' if len(original.shape)==2 else None)
    plt.title(titulo1)
    plt.axis('off')

    plt.subplot(1,2,2)
    plt.imshow(transformada, cmap='gray' if len(transformada.shape)==2 else None)
    plt.title(titulo2)
    plt.axis('off')
    plt.show()

def histograma(img, titulo="Histograma"):
    plt.figure()
    if len(img.shape) == 2:
        plt.hist(img.ravel(), bins=256)
    else:
        colores = ['r','g','b']
        for i, col in enumerate(colores):
            plt.hist(img[:,:,i].ravel(), bins=256, color=col, alpha=0.5)
    plt.title(titulo)
    plt.show()

def transform_rgb(img):
    R = np.clip(1.2*img[:,:,0] + 20, 0, 255)
    G = np.clip(0.8*img[:,:,1], 0, 255)
    B = np.clip(1.5*img[:,:,2], 0, 255)

    return np.stack([R, G, B], axis=2).astype(np.uint8)