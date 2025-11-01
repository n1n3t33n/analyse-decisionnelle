"""
Utilitaires de validation des données
Gère la validation et le nettoyage des données d'entrée
"""
import pandas as pd
from typing import Tuple, List
from models.action import Action

class DataValidator:
    # Mapping des noms de colonnes pour uniformiser les données
    COLUMN_MAPPING = {
        'Actions': 'name',
        'Cout par action (en euros)': 'price',
        'Bénéfice après 2 ans': 'profit_pct',
        'id': 'name',
        'name': 'name',
        'price': 'price',
        'cost': 'price',
        'profit_pct': 'profit_pct'
    }
    
    @staticmethod
    def validate_and_clean_data(df: pd.DataFrame) -> Tuple[pd.DataFrame, List[str]]:
        errors = []
        df.columns = [col.strip() for col in df.columns]
        df = df.rename(columns=DataValidator.COLUMN_MAPPING)
        req = ['name', 'price', 'profit_pct']
        miss = [col for col in req if col not in df.columns]
        if miss:
            errors.append(f"Colonnes manquantes: {miss}. Colonnes trouvées: {df.columns.tolist()}")
            return df, errors
        df = df.dropna(subset=req)
        # Nettoyage des colonnes numériques possibles (gérer %, espaces, virgules)
        for col in ['price', 'profit_pct']:
            # Convertir en string, enlever les %, remplacer ',' par '.' et supprimer caractères non numériques
            df[col] = df[col].astype(str).str.strip()
            df[col] = df[col].str.replace('%', '', regex=False)
            df[col] = df[col].str.replace(',', '.', regex=False)
            # Supprimer tout caractère sauf chiffres, point et signe moins
            df[col] = df[col].str.replace(r'[^0-9.\-]', '', regex=True)
            df[col] = pd.to_numeric(df[col], errors='coerce')
        before = len(df)
        df = df.dropna(subset=['price', 'profit_pct'])
        after = len(df)
        if before != after:
            errors.append(f"{before - after} lignes supprimées (données invalides)")
        return df, errors
    
    @staticmethod
    def create_actions_from_dataframe(df: pd.DataFrame) -> List[Action]:
        actions = []
        for _, row in df.iterrows():
            try:
                action = Action(str(row['name']), float(row['price']), float(row['profit_pct']))
                if action.is_valid():
                    actions.append(action)
            except Exception:
                continue
        return actions