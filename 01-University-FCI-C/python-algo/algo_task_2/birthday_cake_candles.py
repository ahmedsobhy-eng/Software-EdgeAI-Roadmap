def birthdayCakeCandles(candles):
    # Make sure the input is a non-empty list.
    if candles is None:
        raise ValueError("candles cannot be None")
    if not isinstance(candles, list):
        raise ValueError("candles must be a list")
    if len(candles) == 0:
        raise ValueError("candles cannot be empty")

    # Check that every height is a positive number.
    for height in candles:
        if isinstance(height, bool) or not isinstance(height, (int, float)):
            raise ValueError("each candle height must be a number")
        if height <= 0:
            raise ValueError("candle heights must be greater than 0")

    # Find the tallest candle and count how many there are.
    max_height = candles[0]
    tallest_count = 0

    for height in candles:
        if height > max_height:
            max_height = height
            tallest_count = 1
        elif height == max_height:
            tallest_count += 1

    n = len(candles)

    # See if the tallest candles are already in matching positions.
    is_symmetric = True
    for i in range(n // 2):
        left_is_tall = candles[i] == max_height
        right_is_tall = candles[n - 1 - i] == max_height

        if left_is_tall != right_is_tall:
            is_symmetric = False

    if is_symmetric:
        return (max_height, tallest_count, True, candles)

    # With an even number of places, tallest candles must come in pairs.
    if n % 2 == 0 and tallest_count % 2 == 1:
        print("Cannot make a symmetric arrangement: the tallest candles cannot be paired.")
        return (max_height, tallest_count, False, None)

    # Put the tallest candles in pairs, starting at both ends.
    rearranged = [None] * n
    pairs = tallest_count // 2

    for i in range(pairs):
        rearranged[i] = max_height
        rearranged[n - 1 - i] = max_height

    # If there is one tallest candle left, put it in the middle.
    if tallest_count % 2 == 1:
        rearranged[n // 2] = max_height

    # Fill the empty places with the other candles.
    next_candle = 0
    for i in range(n):
        if rearranged[i] is None:
            while candles[next_candle] == max_height:
                next_candle += 1

            rearranged[i] = candles[next_candle]
            next_candle += 1

    return (max_height, tallest_count, False, rearranged)


def show_result(candles):
    try:
        max_height, tallest_count, is_symmetric, rearranged = birthdayCakeCandles(candles)

        print("Candles:", candles)
        print("Max height:", max_height)
        print("Number of tallest candles:", tallest_count)
        print("Is symmetric:", is_symmetric)

        if not is_symmetric:
            print("Rearranged array:", rearranged)

    except ValueError as error:
        print("Candles:", candles)
        print("Error:", error)

    print()


if __name__ == "__main__":
    show_result([4, 4, 1, 3])
    show_result([4, 1, 3, 4])
    show_result([4, 4, 4, 1, 2])
    show_result([4, 1, 2, 3])
    show_result([])
    show_result([4, -2, 1, 3])
