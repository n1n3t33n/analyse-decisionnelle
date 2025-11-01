"""
Contrôleur pour comparer les performances des différents algorithmes
Génère des rapports de comparaison détaillés
"""
from typing import List, Dict, Any
from models.action import Action
from models.investment import InvestmentResult
from .brute_force import BruteForceSolver
from .optimized_solver import OptimizedSolver

class AlgorithmComparator:
    def __init__(self, budget: float = 500000):
        """
        Initialise le comparateur d'algorithmes
        
        Args:
            budget (float): Budget maximum
        """
        self.budget = budget
        self.brute_force_solver = BruteForceSolver(budget)
        self.optimized_solver = OptimizedSolver(budget)
    
    def compare_algorithms(self, actions: List[Action], use_optimized_brute_force: bool = False) -> Dict[str, Any]:
        """
        Compare les performances de tous les algorithmes sur un jeu de données
        
        Args:
            actions (List[Action]): Liste des actions à analyser
            use_optimized_brute_force (bool): Utiliser la version optimisée de la force brute
            
        Returns:
            Dict[str, Any]: Résultats de comparaison détaillés
        """
        results = {}
        
        print("🔄 Exécution de l'algorithme glouton...")
        greedy_result = self.optimized_solver.solve_greedy(actions)
        results['glouton'] = greedy_result
        
        print("🔄 Exécution de la programmation dynamique...")
        dp_result = self.optimized_solver.solve_dynamic_programming(actions)
        results['dynamique'] = dp_result
        
        # Force brute uniquement pour les petits datasets
        if len(actions) <= 20:  # Limite pour la force brute standard
            print("🔄 Exécution de la force brute...")
            if use_optimized_brute_force:
                brute_result = self.brute_force_solver.solve_optimized(actions)
            else:
                brute_result = self.brute_force_solver.solve(actions)
            results['force_brute'] = brute_result
        else:
            print("⚠️  Force brute ignorée (trop d'actions)")
            results['force_brute'] = None
        
        return results
    
    def generate_comparison_report(self, results: Dict[str, InvestmentResult]) -> Dict[str, Any]:
        """
        Génère un rapport détaillé de comparaison
        
        Args:
            results (Dict[str, InvestmentResult]): Résultats des algorithmes
            
        Returns:
            Dict[str, Any]: Rapport de comparaison
        """
        report = {
            'comparison': {},
            'best_algorithm': None,
            'performance_analysis': {}
        }
        
        best_profit = -1
        best_algorithm = None
        
        for algo_name, result in results.items():
            if result is None:
                continue
                
            report['comparison'][algo_name] = {
                'profit': result.total_profit,
                'cost': result.total_cost,
                'execution_time': result.execution_time,
                'actions_count': len(result.portfolio.actions),
                'budget_utilization': result.budget_utilization
            }
            
            if result.total_profit > best_profit:
                best_profit = result.total_profit
                best_algorithm = algo_name
        
        report['best_algorithm'] = best_algorithm
        
        # Analyse de performance relative
        if best_algorithm and best_profit > 0:
            for algo_name, data in report['comparison'].items():
                if algo_name != best_algorithm:
                    profit_ratio = (data['profit'] / best_profit) * 100
                    time_ratio = data['execution_time'] / report['comparison'][best_algorithm]['execution_time']
                    report['performance_analysis'][algo_name] = {
                        'profit_vs_best_percent': profit_ratio,
                        'time_vs_best_ratio': time_ratio
                    }
        
        return report