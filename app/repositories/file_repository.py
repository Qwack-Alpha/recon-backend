from sqlalchemy.orm import Session

from app.models.uploaded_files import UploadedFile


class FileRepository:

    @staticmethod
    def save(
        db: Session,
        uploaded_file: UploadedFile
    ):
        db.add(uploaded_file)
        db.commit()
        db.refresh(uploaded_file)

        return uploaded_file

    @staticmethod
    def find_all(
        db: Session
    ):
        return db.query(
            UploadedFile
        ).all()