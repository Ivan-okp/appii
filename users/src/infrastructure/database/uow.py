from contextlib import asynccontextmanager

from infrastructure.database.base import async_session


class UnitOfWork:

    def __init__(self):
        self.session = async_session()

    def commit(self):
        self.session.commit()

    def rollback(self):
        self.session.rollback()

    def close(self):
        self.session.close()

@asynccontextmanager
async def unit_of_work():
    uow = UnitOfWork()
    try:
        yield uow
        await uow.commit()
    except Exception:
        await uow.rollback()
        raise
    finally:
        await uow.close()