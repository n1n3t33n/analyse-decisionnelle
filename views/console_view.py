"""
Interface console optimisée pour l'optimisateur d'investissement
"""
from typing import List, Dict, Any
from .console_helpers_basic import (
    show_welcome,
    show_file_selection,
    show_loading_info,
    show_algorithm_selection,
    show_processing,
    show_error,
    show_goodbye,
)
from .console_helpers_results import (
    show_results,
    show_comparison,
    show_next_options,
    show_export_options,
    show_export_result,
)

class ConsoleView:
    """Vue console pour l'interface utilisateur"""
    
    def __init__(self):
        self.colors = {
            'reset': '\033[0m', 'red': '\033[91m', 'green': '\033[92m',
            'yellow': '\033[93m', 'blue': '\033[94m', 'cyan': '\033[96m', 'bold': '\033[1m'
        }
    
    def _colorize(self, text: str, color: str) -> str:
        return f"{self.colors[color]}{text}{self.colors['reset']}"
    
    def display_welcome(self):
        show_welcome(self._colorize)
    
    def display_file_selection(self, available_files: List[str], file_info: Dict[str, int]) -> int:
        """Affiche la sélection des fichiers"""
        return show_file_selection(self._colorize, available_files, file_info)
    
    def display_loading_info(self, filename: str, action_count: int, errors: List[str]):
        """Affiche les informations de chargement"""
        show_loading_info(self._colorize, filename, action_count, errors)
    
    def display_algorithm_selection(self, action_count: int) -> str:
        """Affiche la sélection des algorithmes"""
        return show_algorithm_selection(self._colorize, action_count)
    
    def display_processing(self, algorithm: str, total_actions: int):
        """Affiche l'écran de traitement"""
        show_processing(self._colorize, algorithm, total_actions)
    
    def display_results(self, result, export_option: bool = False) -> str:
        """Affiche les résultats détaillés"""
        show_results(self._colorize, result)
        return self._display_next_options(export_option)
    
    def display_comparison(self, results: Dict, report: Dict) -> str:
        """Affiche la comparaison des algorithmes"""
        show_comparison(self._colorize, results, report)
        return self._display_next_options(True)
    
    def _display_next_options(self, export_option: bool) -> str:
        """Affiche les options suivantes"""
        return show_next_options(self._colorize, export_option)
    
    def display_export_options(self, default_name: str) -> Dict:
        """Affiche les options d'export"""
        return show_export_options(self._colorize, default_name)
    
    def display_export_result(self, file_paths: List[str], success: bool):
        """Affiche le résultat de l'export"""
        show_export_result(self._colorize, file_paths, success)
    
    def display_error(self, message: str):
        """Affiche un message d'erreur"""
        show_error(self._colorize, message)
    
    def display_goodbye(self):
        """Affiche l'écran de fin"""
        show_goodbye(self._colorize)