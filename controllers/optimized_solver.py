"""
Contrôleur pour l'algorithme optimisé - LIVRABLE 2
Implémente la programmation dynamique pour résoudre efficacement le problème
"""
import time
from typing import List
from models.action import Action
from models.portfolio import Portfolio
from models.investment import InvestmentResult

class OptimizedSolver:
    def __init__(self, budget: float = 500000):
        """
        Initialise le solveur optimisé
        
        Args:
            budget (float): Budget maximum (500000 F CFA par défaut)
        """
        self.budget = budget
    
    def solve_dynamic_programming(self, actions: List[Action]) -> InvestmentResult:
        """
        Résout le problème par programmation dynamique (0-1 knapsack)
        
        Args:
            actions (List[Action]): Liste des actions disponibles
            
        Returns:
            InvestmentResult: Meilleure solution trouvée
        """
        start_time = time.time()
        
        # Filtrage des actions valides
        valid_actions = [action for action in actions if action.is_valid()]
        n = len(valid_actions)
        
        if n == 0:
            return InvestmentResult(Portfolio(), "Programmation Dynamique", 0)
        
        # Conversion du budget en entier pour l'optimisation
        budget_int = int(self.budget)
        
        # Initialisation de la matrice DP
        # dp[i][b] = profit maximum avec les i premières actions et un budget b
        dp = [[0.0] * (budget_int + 1) for _ in range(n + 1)]
        
        # Remplissage de la matrice DP
        for i in range(1, n + 1):
            action = valid_actions[i - 1]
            action_cost = int(action.price)
            action_profit = action.profit_amount
            
            for b in range(budget_int + 1):
                if action_cost <= b:
                    # Maximum entre ne pas prendre l'action ou la prendre
                    dp[i][b] = max(dp[i - 1][b], 
                                  dp[i - 1][b - action_cost] + action_profit)
                else:
                    # Ne pas prendre l'action
                    dp[i][b] = dp[i - 1][b]
        
        # Reconstruction de la solution optimale
        optimal_portfolio = Portfolio()
        b = budget_int
        
        for i in range(n, 0, -1):
            if dp[i][b] != dp[i - 1][b]:
                action = valid_actions[i - 1]
                optimal_portfolio.add_action(action)
                b -= int(action.price)
        
        execution_time = time.time() - start_time
        
        return InvestmentResult(optimal_portfolio, "Programmation Dynamique", execution_time)
    
    def solve_greedy(self, actions: List[Action]) -> InvestmentResult:
        """
        Résout le problème par algorithme glouton
        Sélectionne les actions avec le meilleur ratio profit/prix
        
        Args:
            actions (List[Action]): Liste des actions disponibles
            
        Returns:
            InvestmentResult: Solution gloutonne
        """
        start_time = time.time()
        
        valid_actions = [action for action in actions if action.is_valid()]
        
        # Tri des actions par ratio profit/prix décroissant
        valid_actions.sort(key=lambda x: x.profit_ratio, reverse=True)
        
        portfolio = Portfolio()
        remaining_budget = self.budget
        
        # Sélection gloutonne
        for action in valid_actions:
            if action.price <= remaining_budget:
                portfolio.add_action(action)
                remaining_budget -= action.price
        
        execution_time = time.time() - start_time
        
        return InvestmentResult(portfolio, "Algorithme Glouton", execution_time)
    
    def solve(self, actions: List[Action]) -> InvestmentResult:
        """
        Méthode principale qui choisit automatiquement la meilleure approche
        Utilise la programmation dynamique par défaut
        
        Args:
            actions (List[Action]): Liste des actions disponibles
            
        Returns:
            InvestmentResult: Meilleure solution trouvée
        """
        return self.solve_dynamic_programming(actions)