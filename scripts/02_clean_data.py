from pathlib import Path
import pandas as pd
import numpy as np
import re

# 1. تحديد المسارات
BASE_DIR = Path(__file__).resolve().parent.parent
raw_path = BASE_DIR / "data" / "raw" / "parsed.jl"
processed_dir = BASE_DIR / "data" / "processed"
processed_dir.mkdir(parents=True, exist_ok=True)
output_path = processed_dir / "cleaned_tourism_reviews.csv"

print("1. جاري قراءة البيانات الخام...")
df = pd.read_json(raw_path, lines=True)

# 2. حذف التكرار والقيم الفارغة
df.drop_duplicates(inplace=True)
df.dropna(subset=['hotel', 'address', 'rating', 'date'], inplace=True)

# 3. تنظيف اسم النزل
df['nom_hotel'] = df['hotel'].str.replace('_', ' ', regex=False).str.strip()

# 4. تقسيم العنوان إلى مدينة وولاية (Feature Engineering)
def parse_address(addr):
    clean_addr = addr.replace('_Governorate', '').replace('_', ' ').strip()
    parts = clean_addr.split()
    if len(parts) >= 2:
        # غالباً الكلمة الأخيرة هي الولاية والباقي المدينة
        gouvernorat = parts[-1]
        ville = " ".join(parts[:-1])
    else:
        ville = clean_addr
        gouvernorat = clean_addr
    return pd.Series([ville, gouvernorat])

print("2. جاري استخراج المدن والولايات...")
df[['ville', 'gouvernorat']] = df['address'].apply(parse_address)

# 5. تنظيف التقييم وصناعة تصنيف المشاعر (Sentiment)
df['note'] = df['rating'] / 10.0

def get_sentiment(note):
    if note >= 4.0:
        return 'Positif'
    elif note == 3.0:
        return 'Neutre'
    else:
        return 'Négatif'

df['categorie_sentiment'] = df['note'].apply(get_sentiment)

# 6. معالجة وتوحيد عمود التاريخ المعقد
print("3. جاري توحيد التواريخ...")
def clean_date(date_str):
    date_str = str(date_str).strip()
    # الحالة 1: صيغة "Dec 2020"
    if re.match(r'^[A-Za-z]{3}\s\d{4}$', date_str):
        return pd.to_datetime(date_str, format='%b %Y', errors='coerce')
    # الحالة 2: صيغة "Jan 17" (بدون سنة -> نضيف 2021 ونأخذ أول الشهر)
    elif re.match(r'^[A-Za-z]{3}\s\d{1,2}$', date_str):
        dt = pd.to_datetime(f"{date_str} 2021", format='%b %d %Y', errors='coerce')
        return dt.replace(day=1) if pd.notnull(dt) else pd.NaT
    return pd.NaT

df['date_mois'] = df['date'].apply(clean_date)
# حذف الأسطر التي لم يُتعرف على تاريخها
df.dropna(subset=['date_mois'], inplace=True)

# استخراج أبعاد الزمن
df['annee'] = df['date_mois'].dt.year
df['mois'] = df['date_mois'].dt.month
df['nom_mois'] = df['date_mois'].dt.month_name()
df['trimestre'] = 'Q' + df['date_mois'].dt.quarter.astype(str)

# 7. Feature Engineering من نص التقييم ثم حذف النص الثقيل
df['nb_mots'] = df['content'].fillna('').apply(lambda x: len(str(x).split()))
df['nombre_avis'] = 1

# اختيار الأعمدة النهائية النظيفة فقط
final_columns = [
    'nom_hotel', 'ville', 'gouvernorat',
    'date_mois', 'annee', 'mois', 'nom_mois', 'trimestre',
    'note', 'categorie_sentiment', 'nb_mots', 'nombre_avis'
]
df_clean = df[final_columns]

# 8. حفظ الملف النظيف
df_clean.to_csv(output_path, index=False, encoding='utf-8')
print(f"تمت العملية بنجاح! عدد الأسطر النظيفة: {len(df_clean)}")
print(f"الملف محفوظ في: {output_path}")
print("\nعينة من البيانات النظيفة:")
print(df_clean.head())  