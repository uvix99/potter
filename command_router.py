from router_result import RouterResult
from utils.logger import logger


class CommandRouter:
    def __init__(self):
        self.commands = []

    def register_many(self, *handlers):
        """Register multiple command handlers."""
        self.commands.extend(handlers)

    def handle(self, command):

        logger.info(f"Router received: {command}")

        for handler in self.commands:
            try:
                result = handler(command)

                if result == RouterResult.EXIT:
                    logger.info("Exit requested.")
                    return RouterResult.EXIT

                if result == RouterResult.HANDLED or result is True:
                    logger.info(f"Handled by {handler.__name__}")
                    return RouterResult.HANDLED

            except Exception:
                logger.exception(
                    f"Error in handler: {handler.__name__}"
                )

        logger.warning("No handler found.")

        return RouterResult.NOT_HANDLED