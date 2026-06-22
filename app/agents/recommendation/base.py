from abc import ABC, abstractmethod


class RecommendationAgent(ABC):

    @abstractmethod
    def recommend(
        self,
        reconciliation,
        root_cause
    ):
        pass