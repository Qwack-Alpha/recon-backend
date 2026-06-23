class RecommendationAgentFactory:

    @staticmethod
    def create():
        return AzureOpenAIRecommendationAgent()