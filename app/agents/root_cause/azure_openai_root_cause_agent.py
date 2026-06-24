import json

from openai import OpenAI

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

        if not reconciliation:

            raise Exception(
                "Reconciliation data missing"
            )

        client = OpenAI(
            base_url=
                settings.AZURE_OPENAI_ENDPOINT,

            api_key=
                settings.AZURE_OPENAI_KEY
        )

        internal_transaction = (
            str(left_transaction)
            if left_transaction
            else "NOT_FOUND"
        )

        bank_transaction = (
            str(right_transaction)
            if right_transaction
            else "NOT_FOUND"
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
{internal_transaction}

Bank Transaction:
{bank_transaction}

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

        response = client.responses.create(
            model=
                settings.AZURE_OPENAI_DEPLOYMENT,

            input=prompt
        )

        content = (
            response.output_text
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