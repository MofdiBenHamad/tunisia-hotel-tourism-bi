
from pathlib import Path
import pandas as pd

# Définir le chemin du projet
BASE_DIR = Path(__file__).resolve().parent.parent

# Chemin du fichier JSON
file_path = BASE_DIR / "data" / "raw" / "parsed.jl"

print("Chargement des données...")
print("Fichier existe :", file_path.exists())

df = pd.read_json(file_path, lines=True)

print(df.head())
print(df.info())
