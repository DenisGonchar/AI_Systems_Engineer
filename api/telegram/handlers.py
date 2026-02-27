from aiogram import Router, F
from aiogram.types import Message
from aiogram.filters import CommandStart

from db.database import AsyncSessionLocal
from application.llm_agent import build_agent
from services.workflow_service import WorkflowService

from utils.logger import Logger

log = Logger()

router = Router()


@router.message(CommandStart())
async def start_handler(message: Message):
    await message.answer(
        'Привет \n\n'
        'Я строительный ассистент. \n'
        'Напиши напиши:\n'
        'Посчитай штукатурку на 10 м2'
    )


@router.message(F.text)
async def main_handler(message: Message):
    
    user_text = message.text
    
    log.info(f'Получил сообщение от пользователя: {user_text}')
    
    async with AsyncSessionLocal() as session:
        workflow_service = WorkflowService(session)
        agent = build_agent(workflow_service)
        
        try:
            response = await agent.achat(user_text)
            
            log.info(f'Ответ агента: {response}')
            
            await message.answer(response.response, parse_mode='Markdown')
            
        except Exception as e:
            log.error(f'Ошибка агента: {e}')
            
            if "max iterations" in str(e).lower():
                await message.answer(
                    "⚠ Запрос слишком сложный или требует уточнения.\n"
                    "Попробуйте переформулировать его."
                )
            else:   
                await message.answer(
                    "Произошла ошибка при обработке запроса."
                )