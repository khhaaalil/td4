from random import random
import numpy as np
from PIL import Image
import matplotlib.pyplot as plt

# Variables
DEFAULT_WIDTH = 500
DEFAULT_HEIGHT = 500
NB_VILLE = 21

# Classe Data pour représenter les données
class Data:
    def __init(self, name="", a=0, b=0 ):
        self.name = name
        self.a = a
        self.b = b

# Classe Point pour représenter les villes
class Point:
    def __init__(self, name="", x=0, y=0):
        self.name = name
        self.x = x
        self.y = y

#Classe neurone pour représenter les neurones
class Neuron:
    def __init__(self, name="", w1=0, w2=0):
        self.name = name
        self.w1 = w1
        self.w2 = w2

# Liste de Points pour les villes
ville = []

# Fonction pour charger les villes depuis un fichier


def load_cities(filename):
    try:
        with open(filename, "r") as file:
            for line in file:
                parts = line.strip().split()
                if len(parts) == 3:
                    name = parts[0]
                    x = int(parts[1]) - 5  # Décalage pour ajuster la position
                    y = int(parts[2]) - 5
                    ville.append(Point(name, x, y))
        print("Villes chargées avec succès.")
    except FileNotFoundError:
        print(f"Erreur : le fichier '{filename}' est introuvable.")
    except Exception as e:
        print(f"Erreur lors du chargement des villes : {e}")

# Fonction pour lire une image PPM et retourner les données de l'image


def read_ppm(filename):
    try:
        img = Image.open(filename).convert("RGB")
        return np.array(img)
    except Exception as e:
        print(f"Erreur lors de la lecture du fichier PPM {filename} : {e}")
        return None

# Fonction pour afficher l'image avec les points des villes et les lignes


def display_map_with_cities(image_data, cities):
    if image_data is None:
        print("Erreur : les données de l'image sont manquantes.")
        return

    # Définir une taille de figure plus grande (par exemple 12x12 pouces)
    plt.figure(figsize=(12, 12))

    # Affiche l'image
    plt.imshow(image_data)
    plt.axis("off")  # Cache les axes

    # Affiche les points pour chaque ville
    x_coords = [city.x for city in cities]
    y_coords = [city.y for city in cities]

    # Tracer les points (rouges) pour chaque ville
    plt.scatter(x_coords, y_coords, color="red", s=30, label="Villes")

    # Trace les lignes entre les villes dans l'ordre (vertes)
    plt.plot(x_coords, y_coords, color="green",
             linewidth=1, label="Lignes entre villes")

    # Ajoute les noms des villes
    for city in cities:
        plt.text(city.x, city.y, city.name, fontsize=8, ha="right")

    # Affiche la carte
    plt.legend()
    plt.show()


def display_khonen(image_data, cities):
    if image_data is None:
        print("Erreur : les données de l'image sont manquantes.")
        return

    # Définir une taille de figure plus grande (par exemple 12x12 pouces)
    plt.figure(figsize=(12, 12))

    # Affiche l'image
    plt.imshow(image_data)
    plt.axis("off")  # Cache les axes


def CreateNeuronSet():
    neuron_set = []
    for i in range(20):
        neuron_set.append(Neuron())
    return neuron_set




#creation tableau de 20 Data
def CreateDataSet():
    dataset = []
    for i in range(20):
        dataset.append(Data())
    return dataset


def InitialiseSet(dataset):
# A faire
    for i in range(len(dataset)):
        dataset[i] = Data(name=f"Data_{i}", a=random.randint(0, 200), b=random.randint(0, 200))
    return dataset

def SortData(Dataset):
# A faire 
    if not Dataset:
        return None
    index = random.randint(0, len(Dataset) - 1)
    return Dataset.pop(index)


# Fonction principale
def main():
    # Charger les villes et l'image
    load_cities("Villes_et_positions_dans_image.txt")
    img_data = read_ppm("carte_france_vierge.ppm")

    # Affiche la carte avec les villes
    display_map_with_cities(img_data, ville)  # Ceci est un example
    while (1):
        # mettre les fonction de mise a jour ainsi que une fonction d'arret

        # display_khonen()
        None


if __name__ == "__main__":
    main()

