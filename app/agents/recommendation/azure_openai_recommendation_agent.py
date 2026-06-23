import json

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
            or not settings.AZURE_OPENAI_KEY
            or not settings.AZURE_OPENAI_DEPLOYMENT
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
You are an enterprise financial reconciliation resolution agent.

Analyze the exception and recommend the most appropriate resolution action.

Match Status:
{reconciliation.match_status}

Difference Amount:
{getattr(reconciliation, 'difference_amount', None)}

Root Cause:
{root_cause.root_cause}

Root Cause Explanation:
{root_cause.explanation}

Root Cause Confidence:
{root_cause.confidence_score}

Priority Rules:

CRITICAL:
- Potential fraud
- High value unreconciled transactions
- Regulatory impact

HIGH:
- Financial impact
- Missing records
- Significant mismatches

MEDIUM:
- Amount differences
- Reference mismatches

LOW:
- Timing differences
- Settlement delays

Return JSON only.

Required JSON format:

{{
    "recommended_action": "",
    "priority": "",
    "confidence_score": 0
}}
"""

        response = (
            client.chat.completions.create(
                model=
                    settings
                    .AZURE_OPENAI_DEPLOYMENT,

                temperature=0.2,

                messages=[
                    {
                        "role": "system",
                        "content":
                            (
                                "You are a senior "
                                "financial operations "
                                "resolution specialist."
                            )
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

        try:

            result = json.loads(
                content
            )

            return {

                "recommended_action":
                    result.get(
                        "recommended_action",
                        "Manual Review"
                    ),

                "priority":
                    result.get(
                        "priority",
                        "MEDIUM"
                    ),

                "confidence_score":
                    int(
                        result.get(
                            "confidence_score",
                            50
                        )
                    )
            }

        except Exception:

            return {

                "recommended_action":
                    content[:1000],

                "priority":
                    "MEDIUM",

                "confidence_score":
                    50
            }