from app.agents.recommendation.base import (
    RecommendationAgent
)


class MockRecommendationAgent(
    RecommendationAgent
):

    def recommend(
        self,
        reconciliation,
        root_cause
    ):

        status = reconciliation.match_status

        if status == "AMOUNT_MISMATCH":

            return {
                "recommended_action":
                    "Auto Adjust Ledger",

                "priority":
                    "HIGH",

                "confidence_score":
                    95
            }

        if status == "MISSING_IN_BANK":

            return {
                "recommended_action":
                    "Wait For Settlement",

                "priority":
                    "MEDIUM",

                "confidence_score":
                    90
            }

        if status == "MISSING_IN_INTERNAL":

            return {
                "recommended_action":
                    "Investigate Internal Records",

                "priority":
                    "HIGH",

                "confidence_score":
                    92
            }

        return {
            "recommended_action":
                "Manual Review",

            "priority":
                "LOW",

            "confidence_score":
                50
        }