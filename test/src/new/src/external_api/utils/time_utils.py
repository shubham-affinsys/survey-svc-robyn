import time
import functools
import logging
logger = logging.getLogger(__name__)


def timeit(func):
    @functools.wraps(func)
    def time_closure(*args, **kwargs):
        """time_wrapper's doc string"""
        start = time.perf_counter()
        result = func(*args, **kwargs)
        time_elapsed = "{:f}".format(time.perf_counter() - start)
        logger.info(f"Time taken for {func.__name__} -> {time_elapsed}")
        return result
    return time_closure
