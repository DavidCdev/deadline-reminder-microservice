import time
import logging

def retry_on_failure(max_attempts=3, wait_time=2):
    def decorator(fn):
        def wrapper(*args, **kwargs):
            attempts = 0
            while attempts < max_attempts:
                try:
                    return fn(*args, **kwargs)
                except Exception as e:
                    attempts += 1
                    logging.warning(f"{fn.__name__} failed (attempt {attempts}): {e}")
                    if attempts == max_attempts:
                        logging.error(f"Giving up after {attempts} attempts.")
                        raise
                    time.sleep(wait_time * (2 ** (attempts-1)))
        return wrapper
    return decorator

