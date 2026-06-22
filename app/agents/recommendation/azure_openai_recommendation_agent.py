from openai import AzureOpenAI

from app.core.config import (
    settings
)

from app.agents.recommendation.base import (
    RecommendationAgent
)


class AzureOpenAIRecommendationAgent(
    RecommendationAgent
):

    def recommend(
        self,
        reconciliation,
        root_cause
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
Provide recommendation.

Match Status:
{reconciliation.match_status}

Root Cause:
{root_cause.root_cause}

Explanation:
{root_cause.explanation}

Return:
1. Recommended Action
2. Priority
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
                            "You are a financial reconciliation analyst."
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
            "recommended_action":
                content[:200],

            "priority":
                "HIGH",

            "confidence_score":
                95
        }