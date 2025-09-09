from datetime import datetime
import pytz

from app.dao.models import QRActionLog
from app.dao.session_maker_fast_api import db

MOSCOW_TZ = pytz.timezone("Europe/Moscow")


from loguru import logger

async def log_qr_action(session, employee_tg_id, guest_tg_id, action, coupon=None):
    try:
        logger.info(f"Создаем запись в QRActionLog: employee={employee_tg_id}, guest={guest_tg_id}, action={action}")
        log = QRActionLog(
            employee_tg_id=employee_tg_id,  # TG ID сотрудника
            guest_tg_id=guest_tg_id,
            action=action,
            coupon=coupon
        )
        logger.info(f"Объект QRActionLog создан, добавляем в сессию")
        session.add(log)
        logger.info(f"Объект добавлен в сессию успешно")
    except Exception as e:
        logger.error(f"Ошибка в log_qr_action: {e}")
        raise
