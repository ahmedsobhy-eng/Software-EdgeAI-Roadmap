import tkinter as tk


def birthdayCakeCandles(candles):
    # Make sure the input is a non-empty list.
    if candles is None:
        raise ValueError("candles cannot be None")
    if not isinstance(candles, list):
        raise ValueError("candles must be a list")
    if len(candles) == 0:
        raise ValueError("candles cannot be empty")

    # Check that every candle height is a positive number.
    for height in candles:
        if not isinstance(height, (int, float)):
            raise ValueError("each candle height must be a number")
        if height <= 0:
            raise ValueError("candle heights must be greater than 0")

    # Find the tallest height and count it in one loop.
    max_height = candles[0]
    tallest_count = 0

    for height in candles:
        if height > max_height:
            max_height = height
            tallest_count = 1
        elif height == max_height:
            tallest_count += 1

    # Check if tallest candles already have matching positions.
    n = len(candles)
    is_symmetric = True

    for i in range(n // 2):
        left_is_tall = candles[i] == max_height
        right_is_tall = candles[n - 1 - i] == max_height
        if left_is_tall != right_is_tall:
            is_symmetric = False

    if is_symmetric:
        return (max_height, tallest_count, True, candles)

    # With an even list, tallest candles must come in pairs.
    if n % 2 == 0 and tallest_count % 2 == 1:
        print("A symmetric arrangement is impossible: one tallest candle has no pair.")
        return (max_height, tallest_count, False, None)

    # Put tallest candles at matching places from both ends.
    rearranged = [None] * n
    pairs = tallest_count // 2

    for i in range(pairs):
        rearranged[i] = max_height
        rearranged[n - 1 - i] = max_height

    if tallest_count % 2 == 1:
        rearranged[n // 2] = max_height

    # Fill the empty places with the other heights.
    next_candle = 0
    for i in range(n):
        if rearranged[i] is None:
            while candles[next_candle] == max_height:
                next_candle += 1
            rearranged[i] = candles[next_candle]
            next_candle += 1

    return (max_height, tallest_count, False, rearranged)


def start_app():
    window = tk.Tk()
    window.title("Birthday Cake Candles")
    window.geometry("600x500")
    window.configure(bg="#EEF3F8")

    tk.Label(
        window,
        text="Birthday Cake Candles",
        font=("Arial", 20, "bold"),
        fg="#19324D",
        bg="#EEF3F8",
    ).pack(pady=(22, 4))

    tk.Label(
        window,
        text="Write candle heights separated by commas.",
        font=("Arial", 10),
        fg="#586A7B",
        bg="#EEF3F8",
    ).pack(pady=(0, 14))

    entry = tk.Entry(window, font=("Arial", 12), width=45)
    entry.pack(ipady=7)
    entry.insert(0, "4, 4, 1, 3")

    examples = [
        ("Sheet example", "4, 4, 1, 3"),
        ("Already symmetric", "4, 1, 3, 4"),
        ("Odd length", "4, 4, 4, 1, 2"),
        ("Impossible", "4, 1, 2, 3"),
        ("Negative", "4, -2, 1, 3"),
        ("Empty list", ""),
    ]

    def load_example(value):
        entry.delete(0, tk.END)
        entry.insert(0, value)

    example_box = tk.Frame(window, bg="#EEF3F8")
    example_box.pack(pady=12)

    for i in range(len(examples)):
        name, value = examples[i]
        tk.Button(
            example_box,
            text=name,
            command=lambda sample=value: load_example(sample),
        ).grid(row=i // 3, column=i % 3, padx=4, pady=4)

    result = tk.StringVar(value="Choose an example or enter heights, then click Calculate.")
    tk.Label(
        window,
        textvariable=result,
        justify="left",
        anchor="nw",
        font=("Arial", 11),
        fg="#19324D",
        bg="white",
        padx=16,
        pady=14,
        width=58,
        height=8,
    ).pack(padx=22, pady=8)

    def calculate():
        try:
            candles = []
            text = entry.get().strip()

            if text != "":
                for part in text.split(","):
                    number = float(part.strip())
                    if number.is_integer():
                        number = int(number)
                    candles.append(number)

            max_height, tallest_count, is_symmetric, rearranged = birthdayCakeCandles(candles)

            message = "Max height: " + str(max_height)
            message += "\nNumber of tallest candles: " + str(tallest_count)
            message += "\nIs symmetric: " + str(is_symmetric)

            if not is_symmetric:
                message += "\nRearranged array: " + str(rearranged)

            result.set(message)
        except ValueError as error:
            result.set("Error: " + str(error))

    tk.Button(
        window,
        text="Calculate",
        command=calculate,
        font=("Arial", 11, "bold"),
        bg="#3769D2",
        fg="white",
        padx=22,
        pady=7,
    ).pack(pady=10)

    entry.bind("<Return>", lambda event: calculate())
    window.mainloop()


if __name__ == "__main__":
    start_app()
