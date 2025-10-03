from dataclasses import dataclass, field
from typing import Dict

@dataclass
class Context:
    current_time: str = ""
    portfolio: Dict[str, float] = field(default_factory=dict)
    cash: float = 100000.0

    def order(self, symbol: str, quantity: float):
        # TODO: Implement order logic
        print(f"Ordering {quantity} of {symbol}")
