import functools
import logging

def error_handler(func):
    @functools.wraps(func)
    def wrapper(*args, **kwargs):
        log_record = {
            "function": func.__name__,
            "args": args,
            "kwargs": kwargs
        }
        try:
            result = func(*args, **kwargs)
            log_record["result"] = result
            logging.info(log_record)
            return result
        except Exception as e:
            log_record["exception"] = str(e)
            logging.error(log_record)
            raise
    return wrapper
