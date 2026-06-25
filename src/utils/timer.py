from functools import wraps
from time import perf_counter


def timer(func):

    @wraps(func)
    def wrapper(*args, **kwargs):

        start = perf_counter()

        result = func(*args, **kwargs)

        print(
            f"{func.__name__} took "
            f"{perf_counter()-start:.2f}s"
        )

        return result

    return wrapper