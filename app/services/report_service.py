from io import BytesIO

from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)

from reportlab.lib.styles import (
    getSampleStyleSheet
)

from app.models.reports import Report

from app.repositories.report_repository import (
    ReportRepository
)

from app.repositories.report_data_repository import (
    ReportDataRepository
)

from app.services.storage_service import (
    StorageService
)


class ReportService:

    @staticmethod
    def generate(
        db,
        report_type
    ):

        file_name = (
            f"{report_type.lower()}_report.pdf"
        )

        pdf_buffer = BytesIO()

        doc = SimpleDocTemplate(
            pdf_buffer
        )

        styles = getSampleStyleSheet()

        content = []

        # ====================================
        # RECONCILIATION SUMMARY
        # ====================================

        if report_type == "RECONCILIATION_SUMMARY":

            summary = (
                ReportDataRepository
                .reconciliation_summary(db)
            )

            root_causes = (
                ReportDataRepository
                .top_root_causes(db)
            )

            recommendations = (
                ReportDataRepository
                .top_recommendations(db)
            )

            content = [

                Paragraph(
                    "ReconSphere AI",
                    styles["Title"]
                ),

                Spacer(1, 20),

                Paragraph(
                    "Reconciliation Summary Report",
                    styles["Heading1"]
                ),

                Spacer(1, 20),

                Paragraph(
                    f"Total Records: {summary['total']}",
                    styles["Normal"]
                ),

                Paragraph(
                    f"Matched Records: {summary['matched']}",
                    styles["Normal"]
                ),

                Paragraph(
                    f"Exceptions: {summary['exceptions']}",
                    styles["Normal"]
                ),

                Paragraph(
                    f"Success Rate: {summary['success_rate']}%",
                    styles["Normal"]
                ),

                Spacer(1, 20),

                Paragraph(
                    "Top Root Causes",
                    styles["Heading2"]
                )
            ]

            for cause in root_causes:

                content.append(
                    Paragraph(
                        f"{cause.root_cause} ({cause.count})",
                        styles["Normal"]
                    )
                )

            content.append(
                Spacer(1, 20)
            )

            content.append(
                Paragraph(
                    "Top Recommendations",
                    styles["Heading2"]
                )
            )

            for rec in recommendations:

                content.append(
                    Paragraph(
                        f"{rec.recommended_action} ({rec.count})",
                        styles["Normal"]
                    )
                )

        # ====================================
        # EXCEPTION REPORT
        # ====================================

        elif report_type == "EXCEPTION_REPORT":

            rows = (
                ReportDataRepository
                .exception_report(db)
            )

            content = [

                Paragraph(
                    "Exception Report",
                    styles["Title"]
                ),

                Spacer(1, 20)
            ]

            for rec, root, recommendation in rows:

                content.append(
                    Paragraph(
                        f"Reconciliation ID: "
                        f"{rec.reconciliation_id}",
                        styles["Heading3"]
                    )
                )

                content.append(
                    Paragraph(
                        f"Status: "
                        f"{rec.match_status}",
                        styles["Normal"]
                    )
                )

                content.append(
                    Paragraph(
                        f"Difference Amount: "
                        f"{rec.difference_amount}",
                        styles["Normal"]
                    )
                )

                if root:

                    content.append(
                        Paragraph(
                            f"Root Cause: "
                            f"{root.root_cause}",
                            styles["Normal"]
                        )
                    )

                if recommendation:

                    content.append(
                        Paragraph(
                            f"Recommendation: "
                            f"{recommendation.recommended_action}",
                            styles["Normal"]
                        )
                    )

                content.append(
                    Spacer(1, 15)
                )

        # ====================================
        # AUDIT REPORT
        # ====================================

        elif report_type == "AUDIT_REPORT":

            audits, executions = (
                ReportDataRepository
                .audit_report(db)
            )

            content = [

                Paragraph(
                    "Audit Report",
                    styles["Title"]
                ),

                Spacer(1, 20),

                Paragraph(
                    "Audit Logs",
                    styles["Heading2"]
                )
            ]

            for audit in audits:

                content.append(
                    Paragraph(
                        f"{audit.action} | "
                        f"{audit.status} | "
                        f"{audit.created_at}",
                        styles["Normal"]
                    )
                )

            content.append(
                Spacer(1, 20)
            )

            content.append(
                Paragraph(
                    "Agent Executions",
                    styles["Heading2"]
                )
            )

            for execution in executions:

                content.append(
                    Paragraph(
                        f"{execution.agent_name} | "
                        f"{execution.status} | "
                        f"{execution.duration_seconds}s",
                        styles["Normal"]
                    )
                )

        # ====================================
        # AGING REPORT
        # ====================================

        elif report_type == "AGING_REPORT":

            rows = (
                ReportDataRepository
                .aging_report(db)
            )

            content = [

                Paragraph(
                    "Aging Report",
                    styles["Title"]
                ),

                Spacer(1, 20)
            ]

            for row in rows:

                content.append(
                    Paragraph(
                        f"Reconciliation ID: "
                        f"{row.reconciliation_id}",
                        styles["Heading3"]
                    )
                )

                content.append(
                    Paragraph(
                        f"Status: "
                        f"{row.match_status}",
                        styles["Normal"]
                    )
                )

                content.append(
                    Paragraph(
                        "Age: 0 Days",
                        styles["Normal"]
                    )
                )

                content.append(
                    Spacer(1, 10)
                )

        else:

            content = [

                Paragraph(
                    "Unknown Report Type",
                    styles["Title"]
                )
            ]

        content.append(
            Spacer(1, 20)
        )

        content.append(
            Paragraph(
                "Generated By ReconSphere AI",
                styles["Italic"]
            )
        )

        doc.build(content)

        pdf_bytes = (
            pdf_buffer.getvalue()
        )

        storage_result = (
            StorageService.upload_report(
                file_bytes=pdf_bytes,
                file_name=file_name
            )
        )

        report = Report(
            report_type=report_type,
            file_name=file_name,
            generated_by=1,
            storage_path=
                storage_result["storage_path"]
        )

        return (
            ReportRepository
            .save(
                db,
                report
            )
        )

    @staticmethod
    def get_reports(
        db
    ):
        return (
            ReportRepository
            .get_all(db)
        )

    @staticmethod
    def get_report(
        db,
        report_id
    ):
        return (
            ReportRepository
            .get_by_id(
                db,
                report_id
            )
        )