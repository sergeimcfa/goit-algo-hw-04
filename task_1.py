import timeit
import random

# --- Реалізація Insertion Sort ---
def insertion_sort(lst):
    for i in range(1, len(lst)):
        key = lst[i]
        j = i - 1
        while j >= 0 and key < lst[j]:
            lst[j + 1] = lst[j]
            j -= 1
        lst[j + 1] = key
    return lst

# --- Реалізація Merge Sort ---
def merge_sort(arr):
    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2
    left_half = arr[:mid]
    right_half = arr[mid:]

    return merge(merge_sort(left_half), merge_sort(right_half))

def merge(left, right):
    merged = []
    left_index = 0
    right_index = 0

    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            merged.append(left[left_index])
            left_index += 1
        else:
            merged.append(right[right_index])
            right_index += 1

    while left_index < len(left):
        merged.append(left[left_index])
        left_index += 1

    while right_index < len(right):
        merged.append(right[right_index])
        right_index += 1

    return merged

# --- Тестування та заміри ---
if __name__ == '__main__':
    data_small = [random.randint(0, 1000) for _ in range(100)]
    data_medium = [random.randint(0, 10000) for _ in range(1000)]
    data_large = [random.randint(0, 100000) for _ in range(10000)]

    # Функція для запуску тесту
    def run_tests(algorithm, data, name):
        # Робимо копію даних, щоб сортування не впливало на наступні тесты
        # number=10 означає, що ми проженемо сортування 10 разів і візьмемо сумарний час
        time = timeit.timeit(lambda: algorithm(data[:]), number=10)
        print(f"{name: <20} | Час виконання: {time:.5f} сек")

    print(f"{'='*10} Результати для малого масиву (100 елементів) {'='*10}")
    run_tests(insertion_sort, data_small, "Insertion Sort")
    run_tests(merge_sort, data_small, "Merge Sort")
    run_tests(sorted, data_small, "Timsort (Built-in)")

    print(f"\n{'='*10} Результати для середнього масиву (1000 елементів) {'='*10}")
    run_tests(insertion_sort, data_medium, "Insertion Sort")
    run_tests(merge_sort, data_medium, "Merge Sort")
    run_tests(sorted, data_medium, "Timsort (Built-in)")

    print(f"\n{'='*10} Результати для великого масиву (10000 елементів) {'='*10}")
    run_tests(insertion_sort, data_large, "Insertion Sort")
    run_tests(merge_sort, data_large, "Merge Sort")
    run_tests(sorted, data_large, "Timsort (Built-in)")
