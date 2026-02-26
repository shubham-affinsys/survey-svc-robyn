from s3client.s3lib import S3Client
from django.conf import settings
import logging

logger = logging.getLogger(__name__)

boto_client = S3Client()

CONTENT_TYPE_MAPPING = {
    "jpeg": "image/jpeg",
    "jpg": "image/jpeg",
    "png": "image/png",
    "pdf": "application/pdf",
    "webp": "image/webp",
    "zip": "application/zip",
    "7z": "application/x-7z-compressed",
    "webm": "video/webm",
    "opus": "video/ogg",
    "ogv": "video/ogg",
    "mp4": "video/mp4",
    "x-matroska": "video/x-matroska",
    "mkv": "video/x-matroska",
    "m4a": "audio/mp4",
    "m3u8": "application/x-mpegURL"
}


def get_obj_path_and_other_from_url(url: str, content_type_map=CONTENT_TYPE_MAPPING) -> tuple:
    external_url = url.split('?')[0]
    internal_url = external_url.replace(f"{settings.S3_EXTERNAL_HOST_URL}", f"{settings.S3_INTERNAL_HOST_URL}")
    object_path = internal_url.split(f"{settings.BUCKET_NAME}/")[-1]
    file_name = object_path.split("/")[-1]
    file_extension = file_name.split(".")[-1]
    content_type = content_type_map.get(file_extension.lower(), "")
    return object_path, content_type


def get_pre_signed_url_from_url(url, content_type_map=CONTENT_TYPE_MAPPING):
    try:
        if url:
            object_path, content_type = get_obj_path_and_other_from_url(url=url, content_type_map=content_type_map)
            logger.warning(f"obj-path : {object_path}, c-type : {content_type}")
            bucket_name = settings.BUCKET_NAME
            link = boto_client.generate_pre_signed_link(bucket_name=bucket_name,
                                                        object_path=object_path,
                                                        expires_in=10000)
            logger.debug(f"Pre signed URL generation Success for : {object_path}")
            return link
        else:
            logger.debug(f"Pre signed URL generation skipped")
            return ""
    except Exception as e:
        logger.exception(f" File Not Found in S3 : {e}")
        return ""
