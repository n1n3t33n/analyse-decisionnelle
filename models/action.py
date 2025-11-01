"""
Modèle représentant une action individuelle
Gère les données et calculs au niveau d'une action
"""
class Action:
    def __init__(self, name: str, price: float, profit_pct: float):
        """
        Initialise une action avec ses propriétés
        
        Args:
            name (str): Nom de l'action
            price (float): Prix d'achat en F CFA
            profit_pct (float): Pourcentage de profit après 2 ans (ex: 0.15 pour 15%)
        """
        self.name = name.strip() if name else ""
        self.price = float(price)
        self.profit_pct = float(profit_pct) / 100  # Conversion en décimal
    
    @property
    def profit_amount(self) -> float:
        """
        Calcule le montant absolu du profit
        Returns:
            float: Profit en F CFA (price * profit_pct)
        """
        return self.price * self.profit_pct
    
    @property
    def profit_ratio(self) -> float:
        """
        Calcule le ratio profit/prix pour l'algorithme glouton
        Returns:
            float: Ratio de profit (profit_amount / price)
        """
        if self.price > 0:
            return self.profit_amount / self.price
        return 0.0
    
    def is_valid(self) -> bool:
        """
        Vérifie si l'action est valide pour l'investissement
        Returns:
            bool: True si l'action est valide
        """
        return (self.name and 
                self.price > 0 and 
                self.profit_pct >= 0 and
                self.price <= 500000)  # Budget maximum
    
    def __str__(self) -> str:
        return f"{self.name}: {self.price:.2f} F CFA -> +{self.profit_pct*100:.2f}%"
    
    def __repr__(self) -> str:
        return f"Action(name='{self.name}', price={self.price}, profit_pct={self.profit_pct})"