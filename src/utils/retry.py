import time

from functools import wraps

from src.utils.logger import logger


def retry(times=3, delay=2):

    def wrapper(func):

        @wraps(func)
        def inner(*args, **kwargs):

            for attempt in range(times):

                try:

                    return func(*args, **kwargs)

                except Exception as e:

                    logger.warning(
                        f"Retry {attempt+1}: {e}"
                    )

                    time.sleep(delay)

            raise Exception("Maximum retries exceeded")

        return inner

    return wrapper