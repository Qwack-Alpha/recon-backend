class RootCauseAgentFactory:

    @staticmethod
    def create():
        return AzureOpenAIRootCauseAgent()