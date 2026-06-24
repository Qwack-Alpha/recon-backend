from fastapi import (
    APIRouter,
    Depends,
    HTTPException
)

from fastapi.responses import (
    RedirectResponse
)

from sqlalchemy.orm import Session

from app.database.database import (
    get_db
)

from app.core.authorization import (
    require_role
)

from app.schemas.report_schema import (
    ReportRequest
)

from app.services.report_service import (
    ReportService
)

from app.services.storage_service import (
    StorageService
)

router = APIRouter(
    prefix="/reports",
    tags=["Reports"]
)


@router.get("")
def get_reports(

    user=Depends(
        require_role("AUDITOR")
    ),

    db: Session = Depends(get_db)
):
    return (
        ReportService
        .get_reports(db)
    )


@router.post("/generate")
def generate_report(

    request: ReportRequest,

    user=Depends(
        require_role("ADMIN")
    ),

    db: Session = Depends(get_db)
):
    return (
        ReportService
        .generate(
            db,
            request.report_type
        )
    )


@router.get(
    "/{report_id}/download"
)
def download_report(

    report_id: int,

    user=Depends(
        require_role("AUDITOR")
    ),

    db: Session = Depends(get_db)
):

    report = (
        ReportService
        .get_report(
            db,
            report_id
        )
    )

    if not report:

        raise HTTPException(
            status_code=404,
            detail="Report not found"
        )

    download_url = (
        StorageService
        .generate_report_download_url(
            report.file_name
        )
    )

    return {
        "report_id": report.report_id,
        "file_name": report.file_name,
        "download_url": download_url
    }