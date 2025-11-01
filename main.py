"""
Point d'entrée principal de l'application d'optimisation d'investissement
Coordinateur MVC pour l'analyse décisionnelle d'investissement
"""
import sys
import os
from typing import Dict, List, Optional

# Ajout du chemin pour les imports
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from controllers.data_loader import DataLoader
from controllers.brute_force import BruteForceSolver
from controllers.optimized_solver import OptimizedSolver
from controllers.algorithm_comparator import AlgorithmComparator
from views.console_view import ConsoleView
from views.results_presenter import ResultsPresenter
from models.investment import InvestmentResult
from app.actions import AppActions

class InvestmentOptimizerApp(AppActions):
    """Application principale de l'optimisateur d'investissement"""
    
    def __init__(self):
        """Initialise l'application avec tous les composants MVC"""
        self.view = ConsoleView()
        self.data_loader = DataLoader()
        self.results_presenter = ResultsPresenter()
        
        # Initialisation des contrôleurs
        self.brute_force = BruteForceSolver()
        self.optimized_solver = OptimizedSolver()
        self.comparator = AlgorithmComparator()
        
        # État de l'application
        self.current_actions = []
        self.current_filename = ""
    
    def run(self):
        """Point d'entrée principal de l'application"""
        try:
            self.view.display_welcome()
            self._main_loop()
        except KeyboardInterrupt:
            self._handle_graceful_exit()
        except Exception as e:
            self._handle_error(e)
    
    def _main_loop(self):
        """Boucle principale de l'application"""
        while True:
            # Étape 1: Sélection du fichier
            file_choice = self._file_selection_step()
            if file_choice == "quit":
                break
            
            if file_choice == "refresh":
                continue
            
            # Étape 2: Sélection de l'algorithme
            algorithm_choice = self._algorithm_selection_step()
            if algorithm_choice == "quit":
                break
            if algorithm_choice == "back":
                continue
            
            # Étape 3: Exécution et affichage des résultats
            self._execution_step(algorithm_choice)
    
    def _file_selection_step(self) -> str:
        """Gère la sélection du fichier de données"""
        while True:
            # Obtenir la liste des fichiers disponibles
            available_files = self.data_loader.get_available_files()
            file_info = self.data_loader.get_file_info()
            
            if not available_files:
                self.view.display_error("Aucun fichier CSV trouvé dans 'data/donnee/'")
                return "quit"
            
            # Afficher la sélection et obtenir le choix
            file_index = self.view.display_file_selection(available_files, file_info)
            
            if file_index == -1:  # Quitter
                return "quit"
            if file_index == -2:  # Rafraîchir
                continue
            
            # Charger le fichier sélectionné
            filename = available_files[file_index]
            actions, errors, total_loaded = self.data_loader.load_file(filename)
            
            if not actions:
                self.view.display_error(f"Aucune action valide dans {filename}")
                continue
            
            # Sauvegarder l'état et afficher les infos
            self.current_actions = actions
            self.current_filename = filename
            self.view.display_loading_info(filename, len(actions), errors)
            
            return "continue"
    
    def _algorithm_selection_step(self) -> str:
        """Gère la sélection de l'algorithme"""
        return self.view.display_algorithm_selection(len(self.current_actions))
    
    def _execution_step(self, algorithm_choice: str):
        return self._actions_execution_step(algorithm_choice)

def main():
    """Fonction principale"""
    app = InvestmentOptimizerApp()
    app.run()

if __name__ == "__main__":
    main()