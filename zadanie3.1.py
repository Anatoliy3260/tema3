def bubble_sort(arr):
    """
    Реализация алгоритма сортировки пузырьком
    Сложность: O(n²) в худшем случае
    """

    sorted_arr = arr.copy()
    n = len(sorted_arr)


    for i in range(n):

        swapped = False


        for j in range(0, n - i - 1):

            if sorted_arr[j] > sorted_arr[j + 1]:

                sorted_arr[j], sorted_arr[j + 1] = sorted_arr[j + 1], sorted_arr[j]
                swapped = True


        if not swapped:
            break

    return sorted_arr


# Примеры использования
print("=" * 60)
print("1. СОРТИРОВКА ПУЗЫРЬКОМ")
print("=" * 60)


numbers1 = [64, 34, 25, 12, 22, 11, 90]
print(f"Исходный список: {numbers1}")
print(f"Отсортированный: {bubble_sort(numbers1)}")
print()


numbers2 = [5, -2, 8, -1, 3, 0, -4]
print(f"Исходный список: {numbers2}")
print(f"Отсортированный: {bubble_sort(numbers2)}")
print()


numbers3 = [1, 2, 3, 4, 5]
print(f"Исходный (отсортированный): {numbers3}")
print(f"После сортировки: {bubble_sort(numbers3)}")
print()