"""
Contrôleur pour l'algorithme de force brute - LIVRABLE 1
Explore toutes les combinaisons possibles pour trouver l'optimum
"""
import itertools
import time
from typing import List, Tuple
from models.action import Action
from models.portfolio import Portfolio
from models.investment import InvestmentResult

class BruteForceSolver:
    def __init__(self, budget: float = 500000):
        """
        Initialise le solveur par force brute
        
        Args:
            budget (float): Budget maximum (500000 F CFA par défaut)
        """
        self.budget = budget
        self.max_combinations = 0
    
    def solve(self, actions: List[Action]) -> InvestmentResult:
        """
        Résout le problème par énumération exhaustive
        
        Args:
            actions (List[Action]): Liste des actions disponibles
        Returns:
            InvestmentResult: Meilleure solution trouvée
        """
        start_time = time.time()
        
        # Filtrage des actions valides et tri par prix (optimisation)
        valid_actions = [action for action in actions if action.is_valid()]
        valid_actions.sort(key=lambda x: x.price)

        # Gestion pour datasets trop grands: bascule vers la version optimisée
        if len(valid_actions) > 22:
            print("⚠️  Dataset trop grand pour la force brute complète; bascule vers la version optimisée.")
            return self.solve_optimized(valid_actions)
        
        best_profit = 0.0
        best_mask = 0

        # Pré-calculs pour accélérer la boucle
        prices = [a.price for a in valid_actions]
        profits = [a.profit_amount for a in valid_actions]
        n = len(valid_actions)

        # Calcul du nombre total de combinaisons possibles
        self.max_combinations = 1 << n

        print(f"🔍 Exploration de {self.max_combinations:,} combinaisons possibles...")

        # Génération et évaluation de toutes les combinaisons sans créer de Portfolio
        for mask in range(self.max_combinations):
            cost = 0.0
            profit = 0.0

            # Accumule coût et profit selon les bits actifs
            for i in range(n):
                if mask & (1 << i):
                    cost += prices[i]
                    # Élagage budget immédiat
                    if cost > self.budget:
                        break
                    profit += profits[i]
            else:
                # Exécuté uniquement si la boucle n'a pas été interrompue
                if profit > best_profit:
                    best_profit = profit
                    best_mask = mask

            # Affichage de progression pour les grands datasets
            if (mask + 1) % max(1, self.max_combinations // 100) == 0:
                progress = (mask + 1) / self.max_combinations * 100
                print(f"📊 Progression: {progress:.1f}% ({mask + 1:,}/{self.max_combinations:,})")

        # Construction du meilleur portefeuille uniquement une fois la meilleure combinaison trouvée
        best_actions = [valid_actions[i] for i in range(n) if best_mask & (1 << i)]
        best_portfolio = Portfolio(best_actions)

        execution_time = time.time() - start_time

        return InvestmentResult(best_portfolio, "Force Brute", execution_time)
    
    def _get_combination_by_index(self, actions: List[Action], index: int) -> List[Action]:
        """
        Génère une combinaison spécifique par index binaire
        
        Args:
            actions (List[Action]): Liste des actions
            index (int): Index de la combinaison (représentation binaire)
        Returns:
            List[Action]: Combinaison d'actions correspondante
        """
        combination = []
        for i, action in enumerate(actions):
            # Vérifie si le i-ème bit est activé dans l'index
            if index & (1 << i):
                combination.append(action)
        return combination
    
    def solve_optimized(self, actions: List[Action]) -> InvestmentResult:
        """
        Version optimisée de la force brute avec élagage précoce
        Pour les datasets trop grands pour la méthode standard
        
        Args:
            actions (List[Action]): Liste des actions disponibles
        Returns:
            InvestmentResult: Meilleure solution trouvée
        """
        start_time = time.time()
        
        valid_actions = [action for action in actions if action.is_valid()]
        valid_actions.sort(key=lambda x: x.profit_ratio, reverse=True)
        
        best_portfolio = Portfolio()
        best_profit = 0.0
        
        # Utilisation de DFS avec élagage
        def dfs(current_index: int, current_portfolio: Portfolio, current_cost: float, current_profit: float):
            nonlocal best_profit, best_portfolio
            
            if current_index >= len(valid_actions):
                return
            
            # Élagage: si le profit potentiel maximum est inférieur au meilleur profit actuel
            remaining_profit = sum(action.profit_amount for action in valid_actions[current_index:])
            if current_profit + remaining_profit <= best_profit:
                return
            
            # Essayer d'ajouter l'action courante
            action = valid_actions[current_index]
            new_cost = current_cost + action.price
            new_profit = current_profit + action.profit_amount
            
            if new_cost <= self.budget:
                if new_profit > best_profit:
                    best_profit = new_profit
                    best_portfolio = Portfolio(current_portfolio.actions + [action])
                
                # Explorer avec l'action incluse
                dfs(current_index + 1, 
                    Portfolio(current_portfolio.actions + [action]), 
                    new_cost, new_profit)
            
            # Explorer sans l'action courante
            dfs(current_index + 1, current_portfolio, current_cost, current_profit)
        
        dfs(0, Portfolio(), 0.0, 0.0)
        execution_time = time.time() - start_time
        
        return InvestmentResult(best_portfolio, "Force Brute Optimisée", execution_time)