import logging
import sys 

class Logger:
    def __init__(self, level=logging.INFO):
        
        """Инициализация логгера только для вывода в консоль."""

        self.logger = logging.getLogger("tg-assistant")
        self.logger.setLevel(level)
        self.logger.handlers.clear()
        self.logger.propagate = False

        # Не пробрасываем сообщения в root-логгер, чтобы избежать дубликатов,
        # особенно если где-то вызван logging.basicConfig()

        console_handler = logging.StreamHandler(sys.stdout)
        console_handler.setLevel(level)

        # Улучшенный формат с указанием файла и строки

        formatter = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(filename)s:%(lineno)d - %(funcName)s - %(message)s')

        console_handler.setFormatter(formatter)
        self.logger.addHandler(console_handler)
        

    def debug(self, message):
        self.logger.debug(message, stacklevel=2)

    def info(self, message):
        self.logger.info(message, stacklevel=2)

    def warning(self, message):
        self.logger.warning(message, stacklevel=2)

    def error(self, message):
        self.logger.error(message, stacklevel=2)