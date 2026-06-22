from app.agents.root_cause.base import (
    RootCauseAgent
)


class MockRootCauseAgent(
    RootCauseAgent
):

    def analyze(
        self,
        reconciliation,
        left_transaction,
        right_transaction
    ):

        status = reconciliation.match_status

        if status == "AMOUNT_MISMATCH":

            return {
                "root_cause":
                    "Possible intermediary bank fee",

                "confidence_score":
                    92,

                "explanation":
                    "Settlement amount differs from internal amount."
            }

        if status == "MISSING_IN_BANK":

            return {
                "root_cause":
                    "Settlement delay",

                "confidence_score":
                    90,

                "explanation":
                    "Transaction not found in bank records."
            }

        if status == "MISSING_IN_INTERNAL":

            return {
                "root_cause":
                    "Unexpected settlement",

                "confidence_score":
                    88,

                "explanation":
                    "Bank transaction exists without internal reference."
            }

        return {
            "root_cause":
                "Unknown",

            "confidence_score":
                50,

            "explanation":
                "Unable to determine cause."
        }