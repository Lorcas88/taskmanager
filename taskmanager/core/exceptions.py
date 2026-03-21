class ValidationError(Exception):
    pass


class DuplicateDataError(ValidationError):
    pass


class DatabaseConnectionError(Exception):
    pass
