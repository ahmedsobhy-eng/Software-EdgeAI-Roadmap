def merge_sort(numbers):
    """Sort a list from smallest to largest using Merge Sort."""
    if len(numbers) <= 1:
        return numbers

    middle = len(numbers) // 2
    left = merge_sort(numbers[:middle])
    right = merge_sort(numbers[middle:])

    result = []
    left_index = 0
    right_index = 0

    # Put the smaller next number into result each time.
    while left_index < len(left) and right_index < len(right):
        if left[left_index] <= right[right_index]:
            result.append(left[left_index])
            left_index += 1
        else:
            result.append(right[right_index])
            right_index += 1

    # Add any numbers left over from either half.
    while left_index < len(left):
        result.append(left[left_index])
        left_index += 1

    while right_index < len(right):
        result.append(right[right_index])
        right_index += 1

    return result


def count_triangular_triplets(nums, start=None, end=None, return_triplets=False):
    """Count different groups of three sides that can make triangles."""
    if not isinstance(nums, list):
        raise ValueError("nums must be a list of numbers")

    for number in nums:
        if isinstance(number, bool) or not isinstance(number, (int, float)):
            raise ValueError("Every item in nums must be a number")

    if start is None:
        start = 0
    if end is None:
        end = len(nums) - 1

    if not isinstance(start, int) or isinstance(start, bool):
        raise ValueError("start must be an integer")
    if not isinstance(end, int) or isinstance(end, bool):
        raise ValueError("end must be an integer")
    if start < 0:
        raise ValueError("start cannot be less than 0")
    if end < 0 or end >= len(nums):
        raise ValueError("end must be a valid index in nums")
    if start > end:
        raise ValueError("start cannot be greater than end")

    # If the chosen part has fewer than three numbers, it cannot make a triangle.
    if end - start + 1 < 3:
        if return_triplets:
            return 0, []
        return 0

    # Copy only the numbers between start and end.
    sub = []
    index = start
    while index <= end:
        sub.append(nums[index])
        index += 1

    sub = merge_sort(sub)
    triplets = []
    count = 0

    # For sorted sides, the two smaller sides must add up to more than the largest.
    for i in range(len(sub) - 2):
        if sub[i] <= 0:
            continue
        if i > 0 and sub[i] == sub[i - 1]:
            continue

        for j in range(i + 1, len(sub) - 1):
            if j > i + 1 and sub[j] == sub[j - 1]:
                continue

            for k in range(j + 1, len(sub)):
                if k > j + 1 and sub[k] == sub[k - 1]:
                    continue

                if sub[i] + sub[j] <= sub[k]:
                    break

                count += 1
                if return_triplets:
                    triplets.append((sub[i], sub[j], sub[k]))

    if return_triplets:
        return count, triplets
    return count


if __name__ == "__main__":
    print("Example 1:")
    print(count_triangular_triplets([10, 50, 1], return_triplets=True))

    print("\nExample 2 (corrected):")
    print(count_triangular_triplets([10, 2, 5, 16, 8, 20], return_triplets=True))

    print("\nExample 2 (raw):")
    print(count_triangular_triplets([10, 2, 5, 1, 8, 20], return_triplets=True))

    print("\nCustom range [0, 2]:")
    print(count_triangular_triplets([3, 4, 5, 10, 12], start=0, end=2, return_triplets=True))

    print("\nRepeated numbers:")
    print(count_triangular_triplets([5, 5, 5, 5, 8], return_triplets=True))

    print("\nNegative and zero numbers:")
    print(count_triangular_triplets([-1, 0, 2, 3, 4], return_triplets=True))

    print("\nFewer than three numbers:")
    print(count_triangular_triplets([4, 5], return_triplets=True))

    print("\nCount only (default return_triplets=False):")
    print(count_triangular_triplets([3, 4, 5, 6, 10]))

    print("\nInvalid range:")
    try:
        count_triangular_triplets([3, 4, 5], start=2, end=1)
    except ValueError as error:
        print(error)
