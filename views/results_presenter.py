"""
Présentateur des résultats pour l'export et la génération de rapports
"""
import pandas as pd
import os
from typing import List, Dict, Any
from datetime import datetime
from models.investment import InvestmentResult
from .export_excel import export_to_excel as _export_to_excel
from .comparison_report import generate_comparison_report as _generate_comparison_report

class ResultsPresenter:
    def __init__(self, output_folder: str = "exports"):
        """
        Initialise le présentateur de résultats
        
        Args:
            output_folder: Dossier de sortie pour les exports
        """
        self.output_folder = output_folder
        self._ensure_output_folder()
    
    def _ensure_output_folder(self) -> None:
        """Crée le dossier d'export s'il n'existe pas"""
        if not os.path.exists(self.output_folder):
            os.makedirs(self.output_folder)
    
    def generate_export_data(self, results: Dict[str, InvestmentResult]) -> Dict[str, Any]:
        """
        Génère les données structurées pour l'export
        
        Args:
            results: Résultats à exporter
            
        Returns:
            Dict: Données structurées pour l'export
        """
        export_data = {
            'metadata': {
                'export_date': datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                'budget_max': 500000,
                'total_algorithms': len([r for r in results.values() if r is not None])
            },
            'summary': {},
            'detailed_results': {}
        }
        
        # Résumé par algorithme
        for algo_name, result in results.items():
            if result is None:
                continue
                
            export_data['summary'][algo_name] = result.to_dict()
            
            # Détails des actions pour chaque algorithme
            export_data['detailed_results'][algo_name] = {
                'actions': [
                    {
                        'name': action.name,
                        'price': action.price,
                        'profit_percentage': action.profit_pct * 100,
                        'profit_amount': action.profit_amount
                    }
                    for action in result.portfolio.get_actions_sorted_by_name()
                ]
            }
        
        return export_data
    
    def export_to_csv(self, export_data: Dict[str, Any], base_filename: str) -> List[str]:
        """
        Exporte les résultats au format CSV
        
        Args:
            export_data: Données à exporter
            base_filename: Nom de base du fichier
            
        Returns:
            List[str]: Liste des chemins des fichiers générés
        """
        generated_files = []
        
        # Fichier de résumé
        summary_data = []
        for algo_name, algo_data in export_data['summary'].items():
            summary_data.append({
                'Algorithme': algo_name,
                'Profit_Total_FCFA': algo_data['total_profit'],
                'Cout_Total_FCFA': algo_data['total_cost'],
                'Utilisation_Budget_Pourcent': algo_data['budget_utilization_percent'],
                'Temps_Execution_Secondes': algo_data['execution_time_seconds'],
                'Nombre_Actions': algo_data['number_of_actions']
            })
        
        if summary_data:
            summary_df = pd.DataFrame(summary_data)
            summary_filename = f"{base_filename}_resume.csv"
            summary_path = os.path.join(self.output_folder, summary_filename)
            summary_df.to_csv(summary_path, index=False, encoding='utf-8')
            generated_files.append(summary_path)
        
        # Fichiers détaillés par algorithme
        for algo_name, algo_data in export_data['detailed_results'].items():
            if algo_data['actions']:
                actions_df = pd.DataFrame(algo_data['actions'])
                detailed_filename = f"{base_filename}_{algo_name}_actions.csv"
                detailed_path = os.path.join(self.output_folder, detailed_filename)
                actions_df.to_csv(detailed_path, index=False, encoding='utf-8')
                generated_files.append(detailed_path)
        
        return generated_files
    
    def export_to_excel(self, export_data: Dict[str, Any], base_filename: str) -> List[str]:
        return _export_to_excel(export_data, base_filename, self.output_folder)
    
    def generate_comparison_report(self, results: Dict[str, InvestmentResult]) -> str:
        return _generate_comparison_report(results)