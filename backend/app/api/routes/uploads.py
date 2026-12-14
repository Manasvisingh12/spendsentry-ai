
from uuid import uuid4

from fastapi import APIRouter, UploadFile, File, HTTPException

from app.config import (
    RAW_DATA_DIR,
    PROCESSED_DATA_DIR,
    ALLOWED_CONTENT_TYPES
)

from app.services.ingestion import (
    process_billing_csv,
    BillingValidationError
)


router = APIRouter(
    prefix="/api/v1/uploads",
    tags=["Billing Uploads"]
)


@router.post("")
async def upload_billing_file(
    file: UploadFile = File(...)
):

    # Validate MIME type when provided.
    if file.content_type not in ALLOWED_CONTENT_TYPES:

        raise HTTPException(
            status_code=415,
            detail="Unsupported file content type. Upload a CSV file."
        )

    try:

        # Validate and process uploaded CSV.
        df = await process_billing_csv(file)

        # Generate unique upload ID.
        upload_id = str(uuid4())

        # Save original uploaded file.
        raw_path = RAW_DATA_DIR / f"{upload_id}.csv"

        await file.seek(0)

        contents = await file.read()

        raw_path.write_bytes(contents)

        # Save validated and normalised dataset.
        processed_path = (
            PROCESSED_DATA_DIR / f"{upload_id}.csv"
        )

        df.to_csv(
            processed_path,
            index=False
        )

        return {
            "message": "Billing file uploaded successfully.",
            "upload_id": upload_id,
            "filename": file.filename,
            "records_processed": len(df),
            "currency": str(df["currency"].iloc[0]),
            "status": "validated"
        }

    except BillingValidationError as exc:

        raise HTTPException(
            status_code=400,
            detail=str(exc)
        )

    except Exception as exc:

        raise HTTPException(
            status_code=500,
            detail="An unexpected error occurred while processing the file."
        )
