### Analyse Décisionnelle ###
=============================

Description

Application Python d'analyse décisionnelle pour optimiser les recommandations d'investissement à court terme (sur 2 ans). Sélectionne le portefeuille d'actions optimal dans la limite d'un budget de 500,000 F CFA.

# Fonctionnalités

Algorithmes Avancées

- Interface console intuitive avec menus interactifs
- Gestion robuste des données CSV avec validation automatique
- Export des résultats en CSV et Excel
- Comparaison détaillée des performances algorithmiques
- Rapports complets avec métriques détaillées

# Installation Rapide

Prérequis
- Python 3.8+
- Environnement virtuel

### Installation

- Installer les dépendances 'pip install -r requirements.txt'

- Placer les fichiers CSV (dataset1&2) dans donnee/

- Lancer l'application avec la commande 'py main.py'

# Format attendu des fichiers CSV

Chaque fichier CSV doit contenir les colonnes suivantes :

| id         | price   | profit_pct |
|------------|---------|------------|
| Share-PLLK | 1994    | 12         |
| Share-XYZ  | 1500    | 8.5        |

- id : nom unique de l'action
- price : coût d'achat en F CFA (entier ou décimal)
- profit_pct : pourcentage de profit sur 2 ans (ex : 12 pour 12%)

Le séparateur peut être `,` ou `;`.
Les valeurs doivent être positives et le prix ≤ 500 000 F CFA.