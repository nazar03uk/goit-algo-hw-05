def binary_search_with_upper_bound(arr, x):
    left = 0
    right = len(arr) - 1
    iterations = 0
    upper_bound_index = None

    while left <= right:
        iterations += 1
        mid = (left + right) // 2
        mid_val = arr[mid]

        if mid_val >= x:
            upper_bound_index = mid
            right = mid - 1
        else:
            left = mid + 1

    upper_bound = arr[upper_bound_index] if upper_bound_index is not None else None
    return iterations, upper_bound


if __name__ == "__main__":
    data = sorted([1.1, 2.5, 3.3, 4.0, 5.7, 7.2])

    tests = [0.5, 2.5, 3.0, 5.8, 10.0]

    for x in tests:
        iters, ub = binary_search_with_upper_bound(data, x)
        print(f"Шукаємо x = {x}")
        print(f"  Масив: {data}")
        print(f"  Ітерацій: {iters}")
        print(f"  Верхня межа: {ub}")
        print("-" * 40)
