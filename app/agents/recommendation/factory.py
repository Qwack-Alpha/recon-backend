from app.core.config import (
    settings
)

from app.agents.recommendation.mock_recommendation_agent import (
    MockRecommendationAgent
)

from app.agents.recommendation.azure_openai_recommendation_agent import (
    AzureOpenAIRecommendationAgent
)


class RecommendationAgentFactory:

    @staticmethod
    def create():

        if (
            settings.AGENT_PROVIDER
            ==
            "AZURE_OPENAI"
        ):
            return (
                AzureOpenAIRecommendationAgent()
            )

        return (
            MockRecommendationAgent()
        )