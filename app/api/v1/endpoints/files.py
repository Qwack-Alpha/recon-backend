from fastapi import (
    APIRouter,
    UploadFile,
    File,
    Form,
    Depends,
    HTTPException
)

from sqlalchemy.orm import Session

from app.database.database import (
    get_db
)

from app.services.file_service import (
    FileService
)

from app.repositories.file_repository import (
    FileRepository
)

from app.core.authorization import (
    require_role
)

router = APIRouter(
    prefix="/files",
    tags=["Files"]
)


@router.post("/upload")
def upload_file(

    user=Depends(
        require_role("ADMIN")
    ),

    source_type: str = Form(...),
    file: UploadFile = File(...),
    db: Session = Depends(get_db)
):

    try:

        uploaded_file = (
            FileService.upload_file(
                db=db,
                uploaded_by=int(
                    user["sub"]
                ),
                source_type=source_type,
                file=file
            )
        )

        return {

            "file_id":
                uploaded_file.file_id,

            "file_name":
                uploaded_file.file_name,

            "source_type":
                uploaded_file.source_type,

            "records_uploaded":
                uploaded_file.records_uploaded,

            "status":
                uploaded_file.status,

            "uploaded_by":
                int(
                    user["sub"]
                )
        }

    except Exception as ex:

        raise HTTPException(
            status_code=400,
            detail=str(ex)
        )


@router.get("")
def get_files(

    user=Depends(
        require_role(
            "ADMIN",
            "AUDITOR"
        )
    ),

    db: Session = Depends(get_db)
):

    files = (
        FileRepository.find_all(
            db
        )
    )

    return [

        {
            "file_id":
                file.file_id,

            "file_name":
                file.file_name,

            "source_type":
                file.source_type,

            "records_uploaded":
                file.records_uploaded,

            "uploaded_by":
                file.uploaded_by,

            "uploaded_at":
                file.uploaded_at
        }

        for file in files
    ]