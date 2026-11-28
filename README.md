# Analyse du Tourisme Hôtelier en Tunisie (ETL & Power BI)

Conception d'un entrepôt de données en étoile et d'un tableau de bord décisionnel analysant 111 561 avis clients sur les établissements hôteliers en Tunisie.

## Architecture du Projet
1. Préparation & Nettoyage (Python  Pandas)  Normalisation des données brutes (`parsed.jl`), nettoyage textuel, calcul du nombre de mots et classification des sentiments (Positif, Neutre, Négatif).
2. Modélisation & ETL (Talend  PostgreSQL)  Conception d'un schéma en étoile (`fact_avis`, `dim_temps`, `dim_hotel`, `dim_sentiment`) et chargement automatisé des 111 561 enregistrements via Talend Open Studio (`Job_Load_Fact_Avis`).
3. Visualisation & KPIs (Power BI  DAX)  Création de mesures dynamiques (`Total Avis`, `Note Moyenne`, `Taux Satisfaction`, `Taux Insatisfaction`, `Moyenne Mots`) et restitution sur 3 pages interactives.

## Modèle en Étoile (Data Warehouse)
![Schéma en étoile](images/page1_vue_ensemble.png)

## Aperçu du Tableau de Bord Power BI

### 1. Vue d'ensemble (KPIs & Évolution temporelle)
![Vue d'ensemble](imagespage1_vue_ensemble.png)

### 2. Analyse géographique (Gouvernorats & Top 10 Villes)
![Analyse géographique](imagespage2_geographie.png)

### 3. Benchmarking des Hôtels
![Benchmarking Hôtels](imagespage3_hotels.png)

## Structure du Dépôt
 `scripts`  Script Python de nettoyage et DDL SQL (`schema_dw.sql`) du Data Warehouse PostgreSQL.
 `etl`  Archive d'export du Job Talend (`Job_Load_Fact_Avis.zip`).
 `powerbi`  Rapport interactif Power BI (`dashboard_tourisme_tunisie.pbix`) et export PDF.
 `images`  Captures d'écran du modèle de données et des pages du tableau de bord.
