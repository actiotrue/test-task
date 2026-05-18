class AppError(Exception):
    message: str = "Internal unknown error"

    def __init__(self, message: str | None = None):
        if message:
            self.message = message
        super().__init__(self.message)


class BadRequestError(AppError):
    message: str = "Bad request"


class ConflictError(AppError):
    message: str = "Conflict"
