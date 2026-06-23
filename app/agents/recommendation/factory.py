from app.core.config import (
    settings
)

from app.agents.recommendation.azure_openai_recommendation_agent import (
    AzureOpenAIRecommendationAgent
)


class RecommendationAgentFactory:

    @staticmethod
    def create():
        return AzureOpenAIRecommendationAgent()