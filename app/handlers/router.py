from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import Command, CommandStart

router = Router()

@router.message(CommandStart())
async def start(message: Message):
    await message.answer("Шалом!")

@router.message(Command(commands=["help"]))
async def command_help(message: Message):
    await message.answer("/help - помощь\n")


@router.message(Command(commands=["get_user_id"]))
async def command_get_user_id(message: Message):
    user_id = message.from_user.id
    await message.answer(f"Ваш ID: {user_id}")

@router.message(Command(commands=["calculate"]))
async def calculate(message: Message):
    for i in range(1, 100 + 1):
        await message.answer(f"i = {i}")