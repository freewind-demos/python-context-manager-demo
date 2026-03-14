# Python 上下文管理器

# 使用 with 语句
with open("test.txt", "r") as f:
    content = f.read()
    print(content)
# 文件自动关闭

# 自定义上下文管理器
class Timer:
    def __enter__(self):
        import time
        self.start = time.time()
        return self

    def __exit__(self, exc_type, exc_val, exc_tb):
        import time
        self.end = time.time()
        print(f"耗时: {self.end - self.start:.4f}秒")

with Timer():
    import time
    time.sleep(0.1)

# 使用 contextlib
from contextlib import contextmanager

@contextmanager
def timer():
    import time
    start = time.time()
    yield
    print(f"耗时: {time.time() - start:.4f}秒")

with timer():
    import time
    time.sleep(0.1)
