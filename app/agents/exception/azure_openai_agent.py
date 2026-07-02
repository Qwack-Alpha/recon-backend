import json

from app.agents.common.azure_client import (
    AzureOpenAIClient,
)

from app.agents.common.json_parser import (
    JsonParser,
)

from app.core.config import settings


class AzureOpenAIExceptionAgent:

    def analyze(
        self,
        context: dict
    ):

        client = AzureOpenAIClient.client()

        prompt = f"""
You are a Senior Cross-Border Payments Operations Analyst working for a Tier-1 Global Bank.

You are investigating a payment reconciliation exception.

Below is the complete investigation context.

<context>

{json.dumps(context, indent=2, default=str)}

</context>

Your responsibilities:

1. Explain exactly what happened.
2. Identify the most probable root cause.
3. Explain why reconciliation failed.
4. Identify the operational domain responsible.
5. Describe the customer/business impact.
6. Recommend concrete operational actions.
7. Mention any risks.
8. Mention any missing information if confidence is reduced.
9. Produce a confidence score between 0 and 100.

Reason using banking knowledge.

Examples:

• Amount differs
→ Amount mismatch.

• Currency differs
→ FX exception.

• Bank transaction missing
→ Missing settlement or missing bank confirmation.

• Settlement delayed
→ Settlement timing issue.

• AML failed
→ Compliance hold.

• Correspondent failed
→ Nostro/Vostro or correspondent routing issue.

Only use information present in the supplied context.

Return ONLY JSON.

{
    "root_cause":"",
    "confidence":0,
    "business_explanation":"",
    "operational_domain":"",
    "business_impact":"",
    "recommended_actions":[]
}
"""

        response = client.responses.create(

            model=settings.AZURE_OPENAI_DEPLOYMENT,

            input=prompt

        )

        return JsonParser.parse(
            response.output_text
        )