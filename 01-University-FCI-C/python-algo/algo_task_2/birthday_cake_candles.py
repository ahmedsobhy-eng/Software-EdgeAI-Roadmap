import math
import tkinter as tk
from tkinter import ttk


def birthdayCakeCandles(candles):
    # Check that the input is a non-empty list.
    if candles is None or not isinstance(candles, list) or len(candles) == 0:
        raise ValueError("Enter a non-empty list of candle heights.")

    # Check that all heights are numbers greater than zero.
    for height in candles:
        if isinstance(height, bool) or not isinstance(height, (int, float)):
            raise ValueError("Every height must be a number.")
        if not math.isfinite(height) or height <= 0:
            raise ValueError("Every height must be a finite number greater than zero.")

    # Find the tallest height and count the tallest candles in one loop.
    max_height = candles[0]
    tallest_count = 0

    for height in candles:
        if height > max_height:
            max_height = height
            tallest_count = 1
        elif height == max_height:
            tallest_count += 1

    n = len(candles)

    # Check whether tallest candles are already in matching positions.
    is_symmetric = True
    for i in range(n // 2):
        left_is_tall = candles[i] == max_height
        right_is_tall = candles[n - 1 - i] == max_height
        if left_is_tall != right_is_tall:
            is_symmetric = False

    if is_symmetric:
        return (max_height, tallest_count, True, candles)

    # If the list length is even, tallest candles must come in pairs.
    if n % 2 == 0 and tallest_count % 2 == 1:
        print("A symmetric arrangement is impossible because one tallest candle has no pair.")
        return (max_height, tallest_count, False, None)

    # Place tallest candles in pairs at the left and right ends.
    rearranged = [None] * n
    pairs = tallest_count // 2

    for i in range(pairs):
        rearranged[i] = max_height
        rearranged[n - 1 - i] = max_height

    # If one tallest candle is left, place it in the middle.
    if tallest_count % 2 == 1:
        rearranged[n // 2] = max_height

    # Fill the other places with the remaining candle heights.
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
    window.geometry("650x560")
    window.configure(bg="#EEF3F8")
    window.resizable(False, False)

    title = tk.Label(
        window,
        text="Birthday Cake Candles",
        font=("Arial", 22, "bold"),
        fg="#183153",
        bg="#EEF3F8",
    )
    title.pack(pady=(24, 4))

    subtitle = tk.Label(
        window,
        text="Enter the candle heights, separated by commas.",
        font=("Arial", 11),
        fg="#5D6D7E",
        bg="#EEF3F8",
    )
    subtitle.pack(pady=(0, 16))

    input_box = tk.Frame(window, bg="white", padx=18, pady=16)
    input_box.pack(fill="x", padx=28)

    tk.Label(input_box, text="Candle heights", font=("Arial", 11, "bold"), bg="white").pack(anchor="w")

    entry = ttk.Entry(input_box, font=("Arial", 12))
    entry.pack(fill="x", pady=(8, 12), ipady=6)
    entry.insert(0, "4, 4, 1, 3")

    examples = tk.Frame(input_box, bg="white")
    examples.pack(anchor="w")
    tk.Label(examples, text="Examples:", bg="white", fg="#5D6D7E").grid(row=0, column=0, padx=(0, 6))

    example_values = [
        ("Sheet", "4, 4, 1, 3"),
        ("Symmetric", "4, 1, 3, 4"),
        ("Odd count", "4, 4, 4, 1, 2"),
        ("Impossible", "4, 1, 2, 3"),
        ("Negative", "4, -2, 1, 3"),
        ("Empty", ""),
    ]

    def load_example(value):
        entry.delete(0, tk.END)
        entry.insert(0, value)

    for i in range(len(example_values)):
        label, value = example_values[i]
        button = ttk.Button(examples, text=label, command=lambda v=value: load_example(v))
        button.grid(row=0, column=i + 1, padx=3)

    result_box = tk.Frame(window, bg="white", padx=18, pady=16)
    result_box.pack(fill="both", expand=True, padx=28, pady=16)

    tk.Label(result_box, text="Result", font=("Arial", 13, "bold"), fg="#183153", bg="white").pack(anchor="w")

    result_text = tk.StringVar(value="Press Calculate to see the result.")
    result_label = tk.Label(
        result_box,
        textvariable=result_text,
        justify="left",
        anchor="nw",
        font=("Consolas", 11),
        fg="#263746",
        bg="white",
        wraplength=540,
    )
    result_label.pack(fill="both", expand=True, pady=(12, 0))

    def calculate():
        try:
            candles = []
            entered_text = entry.get().strip()

            if entered_text != "":
                parts = entered_text.split(",")
                for part in parts:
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

            result_text.set(message)

        except ValueError as error:
            result_text.set("Error: " + str(error))

    calculate_button = ttk.Button(window, text="Calculate", command=calculate)
    calculate_button.pack(pady=(0, 20), ipadx=18, ipady=5)
    entry.bind("<Return>", lambda event: calculate())

    window.mainloop()


if __name__ == "__main__":
    start_app()
