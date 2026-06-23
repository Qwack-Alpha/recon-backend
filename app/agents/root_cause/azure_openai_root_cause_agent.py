import json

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
You are an enterprise financial reconciliation analyst.

Analyze the reconciliation exception and determine the most likely root cause.

Allowed Root Cause Categories:

- TIMING_DIFFERENCE
- AMOUNT_MISMATCH
- DUPLICATE_TRANSACTION
- MISSING_INTERNAL_RECORD
- MISSING_BANK_RECORD
- CURRENCY_CONVERSION
- SETTLEMENT_DELAY
- REFERENCE_MISMATCH
- POTENTIAL_FRAUD
- UNKNOWN

Match Status:
{reconciliation.match_status}

Internal Transaction:
{left_transaction}

Bank Transaction:
{right_transaction}

Rules:

- Use one root cause category only.
- Confidence score must be between 0 and 100.
- Explanation should be concise and business-focused.
- Do not return markdown.
- Return valid JSON only.

Required JSON format:

{{
    "root_cause": "",
    "confidence_score": 0,
    "explanation": ""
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
                                "financial reconciliation "
                                "analyst."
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
                "root_cause":
                    result.get(
                        "root_cause",
                        "UNKNOWN"
                    ),

                "explanation":
                    result.get(
                        "explanation",
                        "No explanation provided"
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
                "root_cause":
                    "UNKNOWN",

                "explanation":
                    content[:2000],

                "confidence_score":
                    50
            }