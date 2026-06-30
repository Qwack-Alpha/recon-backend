from app.agents.common.azure_client import (
    AzureOpenAIClient
)

from app.agents.common.json_parser import (
    JsonParser
)

from app.core.config import settings


class AzureOpenAIExceptionAgent:

    def analyze(from app.agents.common.azure_client import (
    AzureOpenAIClient
)

from app.core.config import settings


class AzureOpenAICopilotAgent:

    def chat(
        self,
        question,
        context
    ):

        prompt = f"""
You are ReconAI Copilot, an enterprise cross-border payment reconciliation
assistant. Be concise, factual, and operational. If unsure, say so.

Context:

{context}

Question:

{question}

Provide a concise enterprise response.
"""

        try:

            return AzureOpenAIClient.complete(prompt)

        except Exception:

            return (
                "The copilot is temporarily unavailable. "
                "Please retry shortly."
            )

        self,
        reconciliation,
        payment_transaction,
        bank_transaction
    ):

        prompt = f"""
You are an enterprise reconciliation analyst.

Analyze the exception.

Reconciliation:
{reconciliation}

Payment:
{payment_transaction}

Bank:
{bank_transaction}

Return ONLY valid JSON.

{{
    "root_cause":"",
    "confidence":0,
    "business_explanation":"",
    "operational_domain":""
}}
"""

        response = AzureOpenAIClient.complete(
            prompt
        )

        return JsonParser.parse(
            response
        )