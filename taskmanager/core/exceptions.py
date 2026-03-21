class ValidationError(Exception):
    pass


class DuplicateDataError(ValidationError):
    pass
