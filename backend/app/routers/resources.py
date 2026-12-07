from uuid import UUID

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from app.database import get_db

from app.schemas.resource import (
    ResourceCreate,
    ResourceUpdate,
    ResourceResponse
)

from app.services.resource_service import (
    get_resources,
    get_resource_by_id,
    create_resource,
    update_resource,
    delete_resource
)

router = APIRouter(
    prefix="/api/resources",
    tags=["resources"]
)


@router.get(
    "",
    response_model=list[ResourceResponse]
)
def read_resources(
    db: Session = Depends(get_db)
):
    return get_resources(db)


@router.get(
    "/{resource_id}",
    response_model=ResourceResponse
)
def read_resource(
    resource_id: UUID,
    db: Session = Depends(get_db)
):
    resource = get_resource_by_id(
        db,
        resource_id
    )

    if not resource:
        raise HTTPException(
            status_code=404,
            detail="Resource not found"
        )

    return resource


@router.post(
    "",
    response_model=ResourceResponse,
    status_code=201
)
def create_new_resource(
    resource: ResourceCreate,
    db: Session = Depends(get_db)
):
    return create_resource(
        db,
        resource
    )


@router.put(
    "/{resource_id}",
    response_model=ResourceResponse
)
def update_existing_resource(
    resource_id: UUID,
    resource: ResourceUpdate,
    db: Session = Depends(get_db)
):
    updated_resource = update_resource(
        db,
        resource_id,
        resource
    )

    if not updated_resource:
        raise HTTPException(
            status_code=404,
            detail="Resource not found"
        )

    return updated_resource


@router.delete(
    "/{resource_id}",
    status_code=204
)
def delete_existing_resource(
    resource_id: UUID,
    db: Session = Depends(get_db)
):
    deleted_resource = delete_resource(
        db,
        resource_id
    )

    if not deleted_resource:
        raise HTTPException(
            status_code=404,
            detail="Resource not found"
        )

    return None
