import logging
import kombu as kombu
import pytz
import json
from datetime import datetime
from django.conf import settings

from .journey_config import TIME_STAMP

logger = logging.getLogger(__name__)

ENABLE_LOGGER_DEBUG = False
class PubSub:
    kombu_conn = kombu.Connection(settings.KOMBU_BROKER_URL)

    @staticmethod
    def produce(tenant, message):
        """
        Responsible for serializing and dumping message into queue
        """
        if ENABLE_LOGGER_DEBUG:
            logger.debug(f'Logging: {message}')
        producer = PubSub.kombu_conn.Producer(serializer="json")
        exchange = kombu.Exchange(tenant, "topic", durable=True)
        queue = kombu.Queue(
            tenant,
            exchange=exchange,
            routing_key=tenant,
        )
        producer.publish(
            message, exchange=exchange, routing_key=queue.routing_key, declare=[queue]
        )
        producer.close()


class COBLogger:
    def __init__(self):
        self.timezone = pytz.timezone(TIME_STAMP)
        tz = pytz.timezone(TIME_STAMP)
        self.offset = tz.utcoffset(datetime.utcnow()).seconds

    @staticmethod
    def get_data(data):
        if data is None:
            return None
        elif type(data) is bytes:
            return data.decode('utf-8')
        elif type(data) is dict:
            return json.dumps(data)
        else:
            return str(data)
    def log_apis(
            self,
            request_id,
            internal_reference,
            external_reference,
            api,
            stage,
            status,
            data,
            exception,
            endpoint,
            session_id,
            log_method="API",
            tenant='default',
    ):
        try:
            message = {}
            message["channel_id"] = "COB"
            message["channel"] = "COB"
            message["method"] = "api"
            message["tenant"] = tenant
            message["request_id"] = request_id
            message["internal_reference"] = internal_reference
            message["external_reference"] = external_reference
            message["session_id"] = internal_reference
            message["api"] = api
            message["stage"] = stage
            message["status"] = status
            message["data"] = COBLogger.get_data(data)
            message["exception"] = exception
            message["endpoint"] = endpoint
            message["timestamp"] = (
                    datetime.now().timestamp()
                    + datetime.now(self.timezone).utcoffset().total_seconds()
            )
            PubSub.produce(tenant, message)
            return message
        except Exception as e:
            logger.exception("Exception in chat logger for message %s", str(e))
            pass

coblogger = COBLogger()
