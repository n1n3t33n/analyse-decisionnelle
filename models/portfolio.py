"""
Modèle représentant un portefeuille d'actions
Gère les calculs et contraintes au niveau du portefeuille
"""
from typing import List
from .action import Action

class Portfolio:
    def __init__(self, actions: List[Action] = None):
        """
        Initialise un portefeuille avec une liste d'actions
        
        Args:
            actions (List[Action]): Liste des actions dans le portefeuille
        """
        self.actions = actions if actions else []
    
    def add_action(self, action: Action) -> None:
        """
        Ajoute une action au portefeuille
        
        Args:
            action (Action): Action à ajouter
        """
        if action and action.is_valid():
            self.actions.append(action)
    
    @property
    def total_cost(self) -> float:
        """
        Calcule le coût total du portefeuille
        Returns:
            float: Coût total en F CFA
        """
        return sum(action.price for action in self.actions)
    
    @property
    def total_profit(self) -> float:
        """
        Calcule le profit total du portefeuille
        Returns:
            float: Profit total en F CFA
        """
        return sum(action.profit_amount for action in self.actions)
    
    def is_within_budget(self, budget: float = 500000) -> bool:
        """
        Vérifie si le portefeuille respecte la contrainte budgétaire
        
        Args:
            budget (float): Budget maximum (500000 par défaut)
        Returns:
            bool: True si le coût total <= budget
        """
        return self.total_cost <= budget
    
    def get_actions_sorted_by_name(self) -> List[Action]:
        """
        Retourne les actions triées par nom
        Returns:
            List[Action]: Actions triées par nom
        """
        return sorted(self.actions, key=lambda x: x.name)
    
    def __len__(self) -> int:
        return len(self.actions)
    
    def __str__(self) -> str:
        return f"Portefeuille: {len(self.actions)} actions, Coût: {self.total_cost:.2f} F CFA, Profit: {self.total_profit:.2f} F CFA"