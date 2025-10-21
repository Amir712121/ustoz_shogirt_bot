from aiogram import Router
from handler import start, partner


def setup_message_router():
    router = Router()
    router.include_router(start.router)
    router.include_router(partner.router)

    return router