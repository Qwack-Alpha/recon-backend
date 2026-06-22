from openai import AzureOpenAI

from app.core.config import (
    settings
)

from app.agents.root_cause.base import (
    RootCauseAgent
)


class AzureOpenAIRootCauseAgent(
    RootCauseAgent
):

    def analyze(
        self,
        reconciliation,
        left_transaction,
        right_transaction
    ):

        if (
            not settings.AZURE_OPENAI_ENDPOINT
            or
            not settings.AZURE_OPENAI_KEY
            or
            not settings.AZURE_OPENAI_DEPLOYMENT
        ):
            raise Exception(
                "Azure OpenAI configuration missing"
            )

        client = AzureOpenAI(
            api_key=
                settings.AZURE_OPENAI_KEY,

            api_version=
                "2024-02-15-preview",

            azure_endpoint=
                settings.AZURE_OPENAI_ENDPOINT
        )

        prompt = f"""
Analyze reconciliation exception.

Match Status:
{reconciliation.match_status}

Internal Transaction:
{left_transaction}

Bank Transaction:
{right_transaction}

Return:
1. Root Cause
2. Explanation
3. Confidence Score
"""

        response = (
            client.chat.completions.create(
                model=
                    settings
                    .AZURE_OPENAI_DEPLOYMENT,

                messages=[
                    {
                        "role": "system",
                        "content":
                            "You are a financial reconciliation expert."
                    },
                    {
                        "role": "user",
                        "content":
                            prompt
                    }
                ]
            )
        )

        content = (
            response
            .choices[0]
            .message
            .content
        )

        return {
            "root_cause":
                content[:200],

            "explanation":
                content,

            "confidence_score":
                95
        }