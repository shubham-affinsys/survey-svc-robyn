import asyncio
from sqlalchemy.engine import Connection
from alembic import context

from extension.bbmaster.src.models.postgresql.user import Base

config = context.config

target_metadata = Base.metadata

DATABASE_URL = config.get_main_option("sqlalchemy.url", None)
tenant = config.attributes.get("tenant", None)
schema = config.attributes.get("schema", None)
concurrency = config.attributes.get("concurrency", "sync")
migrate_service_default_schema = config.attributes.get("migrate_service_default_schema", True)
db_settings = config.attributes.get("db_settings", {})

print('==================', target_metadata)
print('==================', tenant)
print('==================', db_settings)
print('==================', config.get_main_option("sqlalchemy.url"))


def run_migrations_offline() -> None:
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()


def do_run_migrations(connection: Connection) -> None:
    context.configure(connection=connection, target_metadata=target_metadata)

    with context.begin_transaction():
        context.run_migrations()


async def run_async_migrations() -> None:
    from dbtoolkit.postgresql.async_utils import perform_migration_client_system
    tasks = []
    tasks.append(
            asyncio.create_task(perform_migration_client_system(func=do_run_migrations,
                                                                schema_name=schema,
                                                                db_settings=db_settings,
                                                                db_url=DATABASE_URL))
        )

    await asyncio.gather(*tasks)


def run_sync_migrations() -> None:
    from dbtoolkit.postgresql.sync_utils import perform_migration_client_system
    perform_migration_client_system(func=do_run_migrations,
                                    schema_name=schema,
                                    db_settings=db_settings,
                                    db_url=DATABASE_URL)


def run_migrations_online() -> None:
    if concurrency == "sync":
        run_sync_migrations()
    else:
        asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
