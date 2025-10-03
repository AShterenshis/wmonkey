import uuid
from lib.src.models.models import PaperTradingAccount
from lib.src.core.database import get_db_connection

class PaperTradingService:

    def paper_trade_strategy(self, strategy_id: str) -> PaperTradingAccount:
        account_id = str(uuid.uuid4())
        # TODO: Implement actual paper trading logic
        return PaperTradingAccount(
            id=account_id,
            user_id="user1", # TODO: get user from context
            balance=100000.0
        )
