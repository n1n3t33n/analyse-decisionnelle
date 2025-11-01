"""
Contrôleur pour le chargement et traitement des données CSV
Gère la lecture des fichiers et la création des objets métier
"""
import pandas as pd
import os
from typing import List, Tuple, Dict
from models.action import Action
from utils.validators import DataValidator

class DataLoader:
    def __init__(self, data_folder: str = "donnee"):
        """
        Initialise le chargeur de données
        
        Args:
            data_folder (str): Chemin vers le dossier des données
        """
        self.data_folder = data_folder
        self.available_files = self._discover_data_files()
    
    def _discover_data_files(self) -> List[str]:
        """
        Découvre automatiquement les fichiers CSV dans le dossier
        
        Returns:
            List[str]: Liste des noms de fichiers CSV trouvés
        """
        if not os.path.exists(self.data_folder):
            return []
        
        csv_files = [f for f in os.listdir(self.data_folder) 
                    if f.endswith('.csv') and os.path.isfile(os.path.join(self.data_folder, f))]
        return sorted(csv_files)
    
    def load_file(self, filename: str) -> Tuple[List[Action], List[str], int]:
        """
        Charge un fichier CSV spécifique et crée les objets Action
        
        Args:
            filename (str): Nom du fichier à charger
        Returns:
            Tuple[List[Action], List[str], int]: 
                - Liste d'actions valides
                - Liste des erreurs rencontrées
                - Nombre total d'actions chargées
        """
        filepath = os.path.join(self.data_folder, filename)
        
        if not os.path.exists(filepath):
            return [], [f"Fichier non trouvé: {filename}"], 0
        
        try:
            # Lecture du fichier CSV avec différents séparateurs possibles
            for sep in [';', ',', '\t']:
                try:
                    df = pd.read_csv(filepath, sep=sep, encoding='utf-8')
                    if len(df.columns) >= 3:
                        break
                except:
                    continue
            else:
                # Si aucun séparateur ne fonctionne
                df = pd.read_csv(filepath, encoding='utf-8')
            
        except Exception as e:
            try:
                # Essai avec encodage latin-1
                df = pd.read_csv(filepath, sep=';', encoding='latin-1')
            except Exception as e2:
                return [], [f"Erreur lecture {filename}: {e}, {e2}"], 0
        
        # Validation et nettoyage des données
        df_cleaned, errors = DataValidator.validate_and_clean_data(df)

        # Si la validation indique des colonnes manquantes (souvent dû à un encodage),
        # retenter la lecture avec latin-1 puis relancer la validation.
        missing_columns_error = any('Colonnes manquantes' in str(e) for e in errors)
        if missing_columns_error:
            try:
                # Essayer avec séparateur point-virgule et encodage latin-1 (Windows csv courants)
                for sep in [';', ',', '\t']:
                    try:
                        df_alt = pd.read_csv(filepath, sep=sep, encoding='latin-1')
                        if len(df_alt.columns) >= 3:
                            df = df_alt
                            break
                    except:
                        continue
                else:
                    df = pd.read_csv(filepath, encoding='latin-1')

                # Relancer validation sur le DataFrame relu
                df_cleaned, errors = DataValidator.validate_and_clean_data(df)
            except Exception:
                # Si la relecture échoue, conserver les erreurs précédentes
                pass

        # Création des objets Action
        actions = DataValidator.create_actions_from_dataframe(df_cleaned)
        
        total_loaded = len(df_cleaned)
        valid_actions = len(actions)
        
        if valid_actions < total_loaded:
            errors.append(f"{total_loaded - valid_actions} actions invalides filtrées")
        
        return actions, errors, total_loaded
    
    def get_available_files(self) -> List[str]:
        """
        Retourne la liste des fichiers disponibles
        Returns:
            List[str]: Noms des fichiers CSV disponibles
        """
        return self.available_files
    
    def get_file_info(self) -> Dict[str, int]:
        """
        Donne des informations sur tous les fichiers disponibles
        Returns:
            Dict[str, int]: Dictionnaire {nom_fichier: nombre_actions}
        """
        file_info = {}
        for filename in self.available_files:
            actions, _, _ = self.load_file(filename)
            file_info[filename] = len(actions)
        return file_info