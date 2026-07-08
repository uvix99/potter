class CommandRouter:
    def __init__(self):
        self.commands = []

    def register(self, handler):
        """Register a single command handler."""
        self.commands.append(handler)

    def register_many(self, *handlers):
        """Register multiple handlers at once."""
        self.commands.extend(handlers)

    def handle(self, command):
        print(f"[Router] Received: {command}")

        for handler in self.commands:
            try:
                if handler(command):
                    print(f"[Router] Handled by: {handler.__name__}")
                    return True
            except Exception as e:
                print(f"[Router] Error in {handler.__name__}: {e}")

        print("[Router] No handler found.")
        return False