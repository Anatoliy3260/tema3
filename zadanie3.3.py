import time
import random
import matplotlib.pyplot as plt



def bubble_sort(arr):
    arr = arr.copy()
    for i in range(len(arr)):
        for j in range(len(arr) - i - 1):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
    return arr


def selection_sort(arr):
    arr = arr.copy()
    for i in range(len(arr)):
        min_idx = i
        for j in range(i + 1, len(arr)):
            if arr[j] < arr[min_idx]:
                min_idx = j
        arr[i], arr[min_idx] = arr[min_idx], arr[i]
    return arr


def insertion_sort(arr):
    arr = arr.copy()
    for i in range(1, len(arr)):
        key = arr[i]
        j = i - 1
        while j >= 0 and arr[j] > key:
            arr[j + 1] = arr[j]
            j -= 1
        arr[j + 1] = key
    return arr



def compare_algorithms():
    sizes = [100, 200, 300, 400]
    bubble = []
    select = []
    insert = []

    print("Сравнение алгоритмов сортировки:")
    print("Размер | Пузырьком | Выбором | Вставками")
    print("-" * 40)

    for size in sizes:
        data = [random.randint(1, 1000) for _ in range(size)]

        start = time.time()
        bubble_sort(data)
        bubble.append(time.time() - start)

        start = time.time()
        selection_sort(data)
        select.append(time.time() - start)

        start = time.time()
        insertion_sort(data)
        insert.append(time.time() - start)

        print(f"{size:6} | {bubble[-1]:8.4f} | {select[-1]:8.4f} | {insert[-1]:8.4f}")


    plt.plot(sizes, bubble, 'o-', label='Пузырьком')
    plt.plot(sizes, select, 's-', label='Выбором')
    plt.plot(sizes, insert, '^-', label='Вставками')
    plt.xlabel('Размер списка')
    plt.ylabel('Время (секунды)')
    plt.title('Сравнение алгоритмов сортировки')
    plt.legend()
    plt.grid(True)
    plt.show()

    print(f"\nСреднее время выполнения:")
    print(f"Пузырьком: {sum(bubble) / len(bubble):.4f}с")
    print(f"Выбором:   {sum(select) / len(select):.4f}с")
    print(f"Вставками: {sum(insert) / len(insert):.4f}с")


# Тестирование
test = [64, 34, 25, 12, 22, 11, 90]
print("Тест сортировки:")
print("Исходный:", test)
print("Пузырьком:", bubble_sort(test))
print("Выбором:", selection_sort(test))
print("Вставками:", insertion_sort(test))
print()

# Запуск сравнения
compare_algorithms()