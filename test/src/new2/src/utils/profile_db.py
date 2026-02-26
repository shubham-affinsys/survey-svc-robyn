from sqlalchemy import create_engine, Column, String, JSON, Integer, desc, TIMESTAMP, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import QueuePool
from metadata.client import get_journey_conf
from ..utils.bb_utility_methods import TENANT
from ..misc.db import get_engine


# engine =  get_journey_conf(TENANT,"DB_ENGINE")
# host = get_journey_conf(TENANT,"DB_HOST")
# name = get_journey_conf(TENANT,"DB_NAME")
# passwd = get_journey_conf(TENANT,"DB_PASSWORD")
# port = get_journey_conf(TENANT,"DB_PORT")
schema = get_journey_conf(TENANT, "DB_PROFILE_SCHEMA", "bot")
# user = get_journey_conf(TENANT,"DB_USER")


# # Define the database URI (replace with your actual DB credentials)
# # DATABASE_URL = 'postgresql://username:password@localhost:5432/mydatabase'
# DATABASE_URL = f"postgresql://{user}:{passwd}@{host}:{port}/{name}"


# Create a sessionmaker bound to the engine
Session = sessionmaker(bind=get_engine())

# Base class for table definitions
Base = declarative_base()


class Channel(Base):
    __tablename__ = "lite_genericuserdata"
    __table_args__ = {"schema": schema}

    id = Column(Integer, primary_key=True, autoincrement=True)
    tenant = Column(String, primary_key=True)
    channel_id = Column(String, primary_key=True)
    channel_code = Column(String)
    attributes = Column(JSON)
    timestamp = Column(TIMESTAMP(timezone=True), server_default=func.now())


# Create the table if it doesn't exist
Base.metadata.create_all(get_engine(), checkfirst=True)


def get_attributes(tenant: str, channel_id: str, channel_code: str):
    session = Session()  # Create a session
    try:
        # Query the Channel table to get the attributes for the given tenant, channel_id, and channel_code
        channel = (
            session.query(Channel)
            .filter_by(tenant=tenant, channel_id=channel_id, channel_code=channel_code)
            .order_by(desc(Channel.id))
            .first()
        )

        if channel:
            return channel.attributes
        else:
            print(
                f"No record found for tenant: {tenant}, channel_id: {channel_id}, channel_code: {channel_code}"
            )
            return {}  # Return an empty dict if no matching record is found

    except Exception as e:
        print(
            f"Error fetching attributes for tenant: {tenant}, channel_id: {channel_id}, channel_code: {channel_code}. Error: {e}"
        )
        session.rollback()  # Rollback in case of an error
        return {}

    finally:
        session.close()  # Close the session to release the connection


def store_attributes(tenant: str, channel_id: str, channel_code: str, attributes: dict):
    session = Session()  # Create a session
    try:
        # Create a new entry regardless of whether one already exists
        new_channel = Channel(
            tenant=tenant,
            channel_id=channel_id,
            channel_code=channel_code,  # Add appropriate value for channel_code if necessary
            attributes=attributes,
        )
        session.add(new_channel)
        session.commit()  # Commit the changes
        print("New entry added successfully")

        return "Success"

    except Exception as e:
        print(f"Error storing attributes: {e}")
        session.rollback()  # Rollback in case of an error
        return "Failure"

    finally:
        session.close()  # Close the session to release the connection
