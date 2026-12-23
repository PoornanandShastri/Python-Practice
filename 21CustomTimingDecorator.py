# Build a custom Python decorator that measures how long a function takes to execute.
# We need two timestamps:
# 1. Start time before executing the original function.
# 2. End time after executing the original function.

import time
from functools import wraps

def time_execution(func):
    @wraps(func)
    def wrapper():
        start_time=time.perf_counter()
        print(f"Before function execution time:{start_time}")

        result = func()

        end_time=time.perf_counter()
        print(f"After function execution time:{end_time}")
        exe_time = end_time-start_time

        print(f"Execution time: {exe_time:.2f} seconds")

        return result
    return wrapper

@time_execution
def predict():
    time.sleep(2)
    return "Prediction completed"


# Two improvements:
# - time.perf_counter() is preferred for measuring elapsed durations.
# - @wraps(func) preserves the original function's metadata, including its name and docstring.

result = predict()
print(result)