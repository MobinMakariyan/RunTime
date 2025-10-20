import time

def time_it(func):
    def wrapper(*args, **kwargs):
        start = time.time()
        resualt = func(*args, **kwargs)
        end = time.time()
        print(f"running time: {end - start:.7f} second")
        return resualt
    return wrapper

@time_it
def make_list(n):
    return list(range(1, n+1))

print(make_list(10))