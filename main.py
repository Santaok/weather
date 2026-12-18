import statistics
from collections import defaultdict

# ================= ЗАДАЧА 1 =================
def task1():
    print("\n--- ЗАДАЧА 1: Температура ---")
    months = defaultdict(int)
    prev_temp = None
    prev_month = None

    with open('data_weather.txt', encoding='utf-8') as f:
        for line in f:
            parts = line.split()
            if len(parts) < 3:
                continue
            date = parts[1]
            temp = int(parts[2])
            month = int(date.split('-')[1])

            if prev_temp is not None and month == prev_month and temp > prev_temp:
                months[month] += 1

            prev_temp = temp
            prev_month = month

    names = ['Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь',
             'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь']
    for i, name in enumerate(names, 1):
        print(f"{name}: {months[i]}")


# ================= ЗАДАЧА 2 =================
def task2():
    print("\n--- ЗАДАЧА 2: Медиана ---")
    with open('data.txt', encoding='utf-8') as f:
        lines = [l.strip() for l in f if l.strip()]

    print(f"Количество строк в файле: {len(lines)}")

    while True:
        try:
            n = int(input(">> Введите номер строки: "))
        except ValueError:
            print("Ввод завершен.")
            break

        if 1 <= n <= len(lines):
            # убираем запятые и берем числа после номера строки
            parts = lines[n - 1].replace(',', ' ').split()[1:]
            nums = [float(x) for x in parts]
            print(f">> медианное значение в этой строке: {statistics.median(nums)}")
        else:
            print("Нет такой строки")


# ================= ЗАДАЧА 3 =================
def is_valid_utf8(seq):
    i = 0
    n = len(seq)
    while i < n:
        b = seq[i]
        if b < 0x80:                  # 0xxxxxxx (1 байт)
            i += 1
        elif 0xC0 <= b <= 0xDF:       # 110xxxxx 10xxxxxx (2 байта)
            if i + 1 >= n or not (0x80 <= seq[i + 1] <= 0xBF):
                return False
            i += 2
        elif 0xE0 <= b <= 0xEF:       # 1110xxxx ... (3 байта)
            if i + 2 >= n or not (0x80 <= seq[i + 1] <= 0xBF and 0x80 <= seq[i + 2] <= 0xBF):
                return False
            i += 3
        elif 0xF0 <= b <= 0xF7:       # 11110xxx ... (4 байта)
            if i + 3 >= n or not all(0x80 <= seq[j] <= 0xBF for j in range(i + 1, i + 4)):
                return False
            i += 4
        else:
            return False
    return True


def task3():
    print("\n--- ЗАДАЧА 3: Проверка UTF-8 ---")
    with open('codeUTF-8.txt', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                seq = list(map(int, line.split()))
                print(*seq, '>>', is_valid_utf8(seq))


# ================= ЗАДАЧА 4.1 и 4.2 =================
def is_symmetric(tree):
    n = len(tree)

    def check(i, j):
        if i >= n and j >= n:
            return True
        if i >= n or j >= n:
            return False
        if tree[i] != tree[j]:
            return False
        return check(2 * i + 1, 2 * j + 2) and check(2 * i + 2, 2 * j + 1)

    if n == 0:
        return True
    return check(1, 2)


def is_symmetric_verbose(tree):
    n = len(tree)

    def check(i, j, parent_idx=0):
        if i >= n and j >= n:
            return True
        if i >= n or j >= n:
            val_i = tree[i] if i < n else None
            val_j = tree[j] if j < n else None
            print(f"Данные расходятся в узле {parent_idx} (несовпадающие значения: {val_i}, {val_j})")
            return False
        if tree[i] != tree[j]:
            print(f"Данные расходятся в узле {parent_idx} (несовпадающие значения: {tree[i]}, {tree[j]})")
            return False
        return check(2 * i + 1, 2 * j + 2, i) and check(2 * i + 2, 2 * j + 1, i)

    if n == 0:
        return True
    return check(1, 2)


def task4():
    print("\n--- ЗАДАЧА 4 ---")
    print(is_symmetric([1, 2, 2, 3, 4, 4, 3]))    # True
    print(is_symmetric([1, 2, 2, None, 3, None, 3]))  # False
    print(is_symmetric_verbose([1, 2, 2, None, 3, None, 3]))


# ================= ЗАДАЧА 5.1 и 5.2 =================
def same_trees(a, b):
    if len(a) != len(b):
        return False
    return all(x == y for x, y in zip(a, b))


def same_trees_verbose(a, b):
    n = max(len(a), len(b))
    diffs = []
    for i in range(n):
        x = a[i] if i < len(a) else None
        y = b[i] if i < len(b) else None
        if x != y:
            diffs.append((i, x, y))
    if not diffs:
        return True
    print("Несовпадения (индекс, a, b):", diffs)
    return False


def task5():
    print("\n--- ЗАДАЧА 5 ---")
    print(same_trees([1, 2, 3], [1, 2, 3]))        # True
    print(same_trees([1, 2, None], [1, None, 2]))  # False
    print(same_trees([3, 2, 3], [3, 3, 2]))        # False
    print(same_trees_verbose([1, 2, None], [1, None, 2]))


# ================= ЗАДАЧА 6 =================
def hanoi(n, a='A', b='B', c='C'):
    if n == 1:
        print(f"Диск 1: {a} -> {c}")
        return
    hanoi(n - 1, a, c, b)
    print(f"Диск {n}: {a} -> {c}")
    hanoi(n - 1, b, a, c)


def task6():
    print("\n--- ЗАДАЧА 6: Ханойская башня ---")
    hanoi(3)


# ================= ЗАДАЧА 7 =================
class BrowserHistory:
    def __init__(self):
        self.history = []
        self.pos = -1

    def visit(self, url):
        self.history = self.history[:self.pos + 1]
        self.history.append(url)
        self.pos += 1

    def back(self):
        if self.pos > 0:
            self.pos -= 1
        return self.current()

    def forward(self):
        if self.pos < len(self.history) - 1:
            self.pos += 1
        return self.current()

    def current(self):
        return self.history[self.pos] if self.history else None


def task7():
    print("\n--- ЗАДАЧА 7: История браузера ---")
    bh = BrowserHistory()
    bh.visit("google.com")
    bh.visit("youtube.com")
    bh.visit("github.com")
    print("Текущая:", bh.current())
    print("Назад:", bh.back())
    print("Назад:", bh.back())
    print("Вперед:", bh.forward())


# ================= ЗАПУСК =================
if __name__ == "__main__":
    # task1()
    # task2()
    # task3()
    # task4()
    # task5()
    # task6()
    # task7()