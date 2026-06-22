from abc import ABC, abstractmethod


class RootCauseAgent(ABC):

    @abstractmethod
    def analyze(
        self,
        reconciliation,
        left_transaction,
        right_transaction
    ):
        pass