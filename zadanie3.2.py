def selection_sort(arr):
    """
    Реализация алгоритма сортировки выбором
    Сложность: O(n²)
    """
    sorted_arr = arr.copy()
    n = len(sorted_arr)

    for i in range(n):

        min_idx = i


        for j in range(i + 1, n):
            if sorted_arr[j] < sorted_arr[min_idx]:
                min_idx = j


        sorted_arr[i], sorted_arr[min_idx] = sorted_arr[min_idx], sorted_arr[i]

    return sorted_arr


# Примеры использования
print("=" * 60)
print("2. СОРТИРОВКА ВЫБОРОМ")
print("=" * 60)


numbers1 = [64, 34, 25, 12, 22, 11, 90]
print(f"Исходный список: {numbers1}")
print(f"Отсортированный: {selection_sort(numbers1)}")
print()


print("Демонстрация работы сортировки выбором:")
test_list = [29, 10, 14, 37, 13]
print(f"Начальный список: {test_list}")


arr_copy = test_list.copy()
for i in range(len(arr_copy)):
    min_idx = i
    for j in range(i + 1, len(arr_copy)):
        if arr_copy[j] < arr_copy[min_idx]:
            min_idx = j
    if min_idx != i:
        arr_copy[i], arr_copy[min_idx] = arr_copy[min_idx], arr_copy[i]
        print(f"Шаг {i + 1}: {arr_copy} (поменяли {arr_copy[min_idx]} и {arr_copy[i]})")
    else:
        print(f"Шаг {i + 1}: {arr_copy} (элемент уже на месте)")
print()


words = ["banana", "apple", "cherry", "date"]
print(f"Исходные слова: {words}")
print(f"Отсортированные: {selection_sort(words)}")
print()