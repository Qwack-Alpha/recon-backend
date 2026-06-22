from app.core.config import (
    settings
)

from app.agents.root_cause.mock_root_cause_agent import (
    MockRootCauseAgent
)

from app.agents.root_cause.azure_openai_root_cause_agent import (
    AzureOpenAIRootCauseAgent
)


class RootCauseAgentFactory:

    @staticmethod
    def create():

        if (
            settings.AGENT_PROVIDER
            ==
            "AZURE_OPENAI"
        ):
            return (
                AzureOpenAIRootCauseAgent()
            )

        return (
            MockRootCauseAgent()
        )