from pathlib import Path
import pandas as pd
import numpy as np
import re
BASE_DIR = Path(__file__).resolve().parent.parent
raw_path = BASE_DIR / "data" / "raw" / "parsed.jl"
processed_dir = BASE_DIR / "data" / "processed"
processed_dir.mkdir(parents=True, exist_ok=True)
output_path = processed_dir / "cleaned_tourism_reviews.csv"
df = pd.read_json(raw_path, lines=True)
df.drop_duplicates(inplace=True)
df.dropna(subset=['hotel', 'address', 'rating', 'date'], inplace=True)
df['nom_hotel'] = df['hotel'].str.replace('_', ' ', regex=False).str.strip()
def parse_address(addr):
    clean_addr = addr.replace('_Governorate', '').replace('_', ' ').strip()
    parts = clean_addr.split()
    if len(parts) >= 2:
        gouvernorat = parts[-1]
        ville = " ".join(parts[:-1])
    else:
        ville = clean_addr
        gouvernorat = clean_addr
    return pd.Series([ville, gouvernorat])
df[['ville', 'gouvernorat']] = df['address'].apply(parse_address)
df['note'] = df['rating'] / 10.0

def get_sentiment(note):
    if note >= 4.0:
        return 'Positif'
    elif note == 3.0:
        return 'Neutre'
    else:
        return 'Négatif'

df['categorie_sentiment'] = df['note'].apply(get_sentiment)
def clean_date(date_str):
    date_str = str(date_str).strip()
    if re.match(r'^[A-Za-z]{3}\s\d{4}$', date_str):
        return pd.to_datetime(date_str, format='%b %Y', errors='coerce')
    elif re.match(r'^[A-Za-z]{3}\s\d{1,2}$', date_str):
        dt = pd.to_datetime(f"{date_str} 2021", format='%b %d %Y', errors='coerce')
        return dt.replace(day=1) if pd.notnull(dt) else pd.NaT
    return pd.NaT

df['date_mois'] = df['date'].apply(clean_date)ا
df.dropna(subset=['date_mois'], inplace=True)
df['annee'] = df['date_mois'].dt.year
df['mois'] = df['date_mois'].dt.month
df['nom_mois'] = df['date_mois'].dt.month_name()
df['trimestre'] = 'Q' + df['date_mois'].dt.quarter.astype(str)
df['nb_mots'] = df['content'].fillna('').apply(lambda x: len(str(x).split()))
df['nombre_avis'] = 1
final_columns = [
    'nom_hotel', 'ville', 'gouvernorat',
    'date_mois', 'annee', 'mois', 'nom_mois', 'trimestre',
    'note', 'categorie_sentiment', 'nb_mots', 'nombre_avis'
]
df_clean = df[final_columns]
df_clean.to_csv(output_path, index=False, encoding='utf-8')
print(f"L'opération a été effectuée avec succès ! Nombre de lignes nettoyées: {len(df_clean)}")
print(f"Le fichier est enregistré dans: {output_path}")
print("\nÉchantillon de données nettoyées:")
print(df_clean.head())  
