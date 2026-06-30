from app.agents.common.azure_client import (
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
