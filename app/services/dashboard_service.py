from app.repositories.dashboard_repository import (
    DashboardRepository
)


class DashboardService:

    @staticmethod
    def get_summary(
        db
    ):
        total = (
            DashboardRepository
            .get_total_records(db)
        )

        matched = (
            DashboardRepository
            .get_matched_count(db)
        )

        exceptions = (
            DashboardRepository
            .get_exception_count(db)
        )

        success_rate = 0

        if total > 0:
            success_rate = round(
                (matched / total) * 100,
                2
            )

        return {
            "totalRecords": total,
            "matched": matched,
            "exceptions": exceptions,
            "autoResolved": 0,
            "pendingReview": exceptions,
            "successRate": success_rate
        }

    @staticmethod
    def get_exception_breakdown(
        db
    ):
        rows = (
            DashboardRepository
            .get_exception_breakdown(db)
        )

        return [
            {
                "reason": row[0],
                "count": row[1]
            }
            for row in rows
        ]

    @staticmethod
    def get_trends(
        db
    ):
        rows = (
            DashboardRepository
            .get_daily_trends(db)
        )

        return {
            "daily": [
                {
                    "date": str(row[0]),
                    "count": row[1]
                }
                for row in rows
            ]
        }