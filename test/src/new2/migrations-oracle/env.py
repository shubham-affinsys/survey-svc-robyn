import asyncio
from sqlalchemy.engine import Connection
from alembic import context
from database_utils.postgresql.database_settings import DATABASE_URL

config = context.config
config.set_main_option("sqlalchemy.url", DATABASE_URL)

target_metadata = Base.metadata

tenants = config.attributes.get("tenants", None)
concurrency = config.attributes.get("concurrency", "sync")
skip_default_tenants = config.attributes.get("skip_default_tenant", False)


def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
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
    """In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    from database_utils.postgresql.async_utils import perform_migration
    tasks = []
    if tenants:
        for tenant in tenants:
            tasks.append(
                asyncio.create_task(perform_migration(do_run_migrations, tenant))
            )

    if not skip_default_tenants:
        tasks.append(asyncio.create_task(perform_migration(do_run_migrations)))

    await asyncio.gather(*tasks)


def run_sync_migrations() -> None:
    """Run migrations in 'online' mode.

    In this scenario we need to create an Engine
    and associate a connection with the context.

    """
    from database_utils.postgresql.sync_utils import perform_migration

    if tenants:
        for tenant in tenants:
            perform_migration(do_run_migrations, tenant)

    if not skip_default_tenants:
        perform_migration(do_run_migrations)


def run_migrations_online() -> None:
    """Run migrations in 'online' mode."""
    if concurrency == "sync":
        run_sync_migrations()
    else:
        asyncio.run(run_async_migrations())


if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()