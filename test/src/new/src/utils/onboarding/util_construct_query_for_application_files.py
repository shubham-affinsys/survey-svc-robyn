import logging
from sqlalchemy import select
from sqlalchemy.sql import and_
from onboarding.models import ApplicationFiles

logger = logging.getLogger(__name__)


def construct_query_for_application_files(data: dict, identity: dict):
    try:
        conditions = []
        tenant = identity.get('tenant', '')
        column = getattr(ApplicationFiles, "tenant")
        conditions.append(column == tenant)
        if data.get("id"):
            column = getattr(ApplicationFiles, "id")
            conditions.append(column == data.get("id"))
        if data.get("version_no"):
            column = getattr(ApplicationFiles, "version_no")
            conditions.append(column == data.get("version_no"))
        if data.get("internal_reference"):
            column = getattr(ApplicationFiles, "internal_reference")
            conditions.append(column == data.get("internal_reference"))
        if data.get("external_reference"):
            column = getattr(ApplicationFiles, "external_reference")
            conditions.append(column == data.get("external_reference"))
        if data.get("screen_name"):
            column = getattr(ApplicationFiles, "screen_name")
            conditions.append(column == data.get("screen_name"))
        if data.get("key_name"):
            column = getattr(ApplicationFiles, "key_name")
            conditions.append(column == data.get("key_name"))
        if data.get("bucket_name"):
            column = getattr(ApplicationFiles, "bucket_name")
            conditions.append(column == data.get("bucket_name"))
        if data.get("obj_path"):
            column = getattr(ApplicationFiles, "obj_path")
            conditions.append(column == data.get("obj_path"))
        if data.get("internal_file_name_reference"):
            column = getattr(ApplicationFiles, "internal_file_name_reference")
            conditions.append(column == data.get("internal_file_name_reference"))
        if data.get("external_file_name_reference"):
            column = getattr(ApplicationFiles, "external_file_name_reference")
            conditions.append(column == data.get("external_file_name_reference"))
        if data.get("file_extension"):
            column = getattr(ApplicationFiles, "file_extension")
            conditions.append(column == data.get("file_extension"))
        if data.get("content_type"):
            column = getattr(ApplicationFiles, "content_type")
            conditions.append(column == data.get("content_type"))
        if data.get("uploaded_by_uuid"):
            column = getattr(ApplicationFiles, "uploaded_by_uuid")
            conditions.append(column == data.get("uploaded_by_uuid"))
        if data.get("uploaded_by"):
            column = getattr(ApplicationFiles, "uploaded_by")
            conditions.append(column == data.get("uploaded_by"))
        if data.get("uploaded_by_provider"):
            column = getattr(ApplicationFiles, "uploaded_by_provider")
            conditions.append(column == data.get("uploaded_by_provider"))
        if data.get("upload_timestamp"):
            column = getattr(ApplicationFiles, "upload_timestamp")
            conditions.append(column == data.get("upload_timestamp"))
        if data.get("file_upload_status"):
            column = getattr(ApplicationFiles, "file_upload_status")
            conditions.append(column == data.get("file_upload_status"))
        if conditions:
            stmt = select(
                ApplicationFiles.id,
                ApplicationFiles.tenant,
                ApplicationFiles.version_no,
                ApplicationFiles.internal_reference,
                ApplicationFiles.external_reference,
                ApplicationFiles.screen_name,
                ApplicationFiles.key_name,
                ApplicationFiles.bucket_name,
                ApplicationFiles.obj_path,
                ApplicationFiles.internal_file_name_reference,
                ApplicationFiles.external_file_name_reference,
                ApplicationFiles.file_extension,
                ApplicationFiles.content_type,
                ApplicationFiles.uploaded_by_uuid,
                ApplicationFiles.uploaded_by,
                ApplicationFiles.uploaded_by_provider,
                ApplicationFiles.upload_timestamp,
                ApplicationFiles.file_upload_status
            ).where(and_(*conditions))
            return stmt
        return []
    except AttributeError as e:
        logger.exception(f"Exception (construct_query_for_application_files) -> : Unhandled AttributeError : {e}")
        raise e
    except Exception as e:
        logger.exception(f"Exception (construct_query_for_application_files) -> : Unhandled Exception : {e}")
        raise e
