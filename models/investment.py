"""
Modèle représentant le résultat d'un investissement
Stocke la solution et les métriques de performance
"""
from typing import List
from .action import Action
from .portfolio import Portfolio
import time

class InvestmentResult:
    def __init__(self, portfolio: Portfolio, algorithm_name: str, execution_time: float = 0.0):
        """
        Initialise un résultat d'investissement
        
        Args:
            portfolio (Portfolio): Portefeuille sélectionné
            algorithm_name (str): Nom de l'algorithme utilisé
            execution_time (float): Temps d'exécution en secondes
        """
        self.portfolio = portfolio
        self.algorithm_name = algorithm_name
        self.execution_time = execution_time
        self.timestamp = time.time()
    
    @property
    def total_cost(self) -> float:
        """Coût total du portefeuille"""
        return self.portfolio.total_cost
    
    @property
    def total_profit(self) -> float:
        """Profit total du portefeuille"""
        return self.portfolio.total_profit
    
    @property
    def budget_utilization(self) -> float:
        """
        Calcule le taux d'utilisation du budget
        Returns:
            float: Pourcentage du budget utilisé (0-100)
        """
        return (self.total_cost / 500000) * 100 if 500000 > 0 else 0
    
    def to_dict(self) -> dict:
        """
        Convertit le résultat en dictionnaire pour export
        Returns:
            dict: Représentation dictionnaire du résultat
        """
        return {
            'algorithm': self.algorithm_name,
            'total_cost': self.total_cost,
            'total_profit': self.total_profit,
            'budget_utilization_percent': self.budget_utilization,
            'execution_time_seconds': self.execution_time,
            'number_of_actions': len(self.portfolio.actions),
            'actions': [{'name': action.name, 
                        'price': action.price, 
                        'profit_pct': action.profit_pct * 100,
                        'profit_amount': action.profit_amount} 
                       for action in self.portfolio.get_actions_sorted_by_name()]
        }
    
    def __str__(self) -> str:
        return (f"{self.algorithm_name}: "
                f"{len(self.portfolio.actions)} actions, "
                f"Coût: {self.total_cost:.2f} F CFA, "
                f"Profit: {self.total_profit:.2f} F CFA, "
                f"Temps: {self.execution_time:.4f}s")