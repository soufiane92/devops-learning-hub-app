from uuid import UUID

from sqlalchemy.orm import Session

from app.models.resource import Resource
from app.schemas.resource import ResourceCreate


def get_resources(db: Session):
    return db.query(Resource).all()


def get_resource_by_id(
    db: Session,
    resource_id: UUID
):
    return (
        db.query(Resource)
        .filter(Resource.id == resource_id)
        .first()
    )


def create_resource(
    db: Session,
    resource: ResourceCreate
):
    db_resource = Resource(
        title=resource.title,
        category=resource.category,
        url=resource.url,
        description=resource.description
    )

    db.add(db_resource)
    db.commit()
    db.refresh(db_resource)

    return db_resource


def update_resource(
    db: Session,
    resource_id: UUID,
    resource_data: ResourceCreate
):
    resource = get_resource_by_id(
        db,
        resource_id
    )

    if not resource:
        return None

    resource.title = resource_data.title
    resource.category = resource_data.category
    resource.url = resource_data.url
    resource.description = resource_data.description

    db.commit()
    db.refresh(resource)

    return resource


def delete_resource(
    db: Session,
    resource_id: UUID
):
    resource = get_resource_by_id(
        db,
        resource_id
    )

    if not resource:
        return None

    db.delete(resource)
    db.commit()

    return resource

