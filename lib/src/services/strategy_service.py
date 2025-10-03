import uuid
from lib.src.models.models import Strategy
from lib.src.core.database import get_db_connection

class StrategyService:

    def create_strategy(self, name: str, description: str, code: str) -> Strategy:
        strategy_id = str(uuid.uuid4())
        conn = get_db_connection()
        cursor = conn.cursor()
        cursor.execute(
            "INSERT INTO strategies (id, name, description, code) VALUES (?, ?, ?, ?)",
            (strategy_id, name, description, code)
        )
        conn.commit()
        conn.close()
        return Strategy(id=strategy_id, name=name, description=description, code=code)
