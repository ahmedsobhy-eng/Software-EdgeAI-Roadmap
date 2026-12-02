import math
import tkinter as tk
from tkinter import ttk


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
        if not math.isfinite(height):
            raise ValueError("candle heights must be finite numbers")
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


BACKGROUND = "#F3F6FA"
NAVY = "#19324D"
BLUE = "#3769D2"
GOLD = "#F2A93B"
GREEN = "#168A72"
RED = "#C74A4A"
TEXT = "#24364B"
MUTED = "#718096"


def draw_candles(canvas, candles, max_height):
    canvas.delete("all")

    width = canvas.winfo_width()
    height = canvas.winfo_height()
    if width < 50 or height < 50:
        return

    left_space = 28
    right_space = 28
    top_space = 30
    bottom = height - 28
    available_height = bottom - top_space
    slot_width = (width - left_space - right_space) / len(candles)
    candle_width = slot_width * 0.48

    for i in range(len(candles)):
        candle_height = candles[i] / max_height * available_height
        if candle_height < 5:
            candle_height = 5

        center = left_space + slot_width * i + slot_width / 2
        top = bottom - candle_height
        color = GOLD if candles[i] == max_height else BLUE

        # The thin line and rectangle make each bar look like a candle.
        canvas.create_line(center, top - 8, center, bottom, fill=color, width=2)
        canvas.create_rectangle(
            center - candle_width / 2,
            top,
            center + candle_width / 2,
            bottom,
            fill=color,
            outline="",
        )
        canvas.create_text(
            center,
            top - 16,
            text=str(candles[i]),
            fill=TEXT,
            font=("Segoe UI", 9, "bold"),
        )


def start_app():
    root = tk.Tk()
    root.title("Birthday Cake Candles")
    root.geometry("900x690")
    root.minsize(760, 620)
    root.configure(bg=BACKGROUND)

    style = ttk.Style()
    style.theme_use("clam")
    style.configure("TFrame", background=BACKGROUND)
    style.configure("Card.TFrame", background="white")
    style.configure("TLabel", background=BACKGROUND, foreground=TEXT, font=("Segoe UI", 10))
    style.configure("Title.TLabel", background=BACKGROUND, foreground=NAVY, font=("Segoe UI", 23, "bold"))
    style.configure("Hint.TLabel", background=BACKGROUND, foreground=MUTED, font=("Segoe UI", 10))
    style.configure("CardTitle.TLabel", background="white", foreground=NAVY, font=("Segoe UI", 12, "bold"))
    style.configure("Value.TLabel", background="white", foreground=TEXT, font=("Segoe UI", 11, "bold"))
    style.configure("Primary.TButton", font=("Segoe UI", 10, "bold"), padding=(18, 10))
    style.map("Primary.TButton", background=[("!disabled", BLUE), ("active", "#2856B7")], foreground=[("!disabled", "white")])
    style.configure("Example.TButton", font=("Segoe UI", 9), padding=(8, 5))

    page = ttk.Frame(root, padding=24)
    page.pack(fill="both", expand=True)

    ttk.Label(page, text="Birthday Cake Candles", style="Title.TLabel").pack(anchor="w")
    ttk.Label(
        page,
        text="Find the tallest candles and check whether they are arranged symmetrically.",
        style="Hint.TLabel",
    ).pack(anchor="w", pady=(4, 18))

    input_card = ttk.Frame(page, style="Card.TFrame", padding=18)
    input_card.pack(fill="x")
    ttk.Label(input_card, text="Candle heights", style="CardTitle.TLabel").pack(anchor="w")
    ttk.Label(
        input_card,
        text="Enter positive numbers separated by commas.",
        background="white",
        foreground=MUTED,
    ).pack(anchor="w", pady=(3, 10))

    entry = ttk.Entry(input_card, font=("Segoe UI", 12))
    entry.pack(fill="x", ipady=7)
    entry.insert(0, "4, 4, 1, 3")

    examples = ttk.Frame(input_card, style="Card.TFrame")
    examples.pack(fill="x", pady=(10, 0))
    ttk.Label(examples, text="Try an example:", background="white", foreground=MUTED).pack(side="left", padx=(0, 8))

    example_values = [
        ("4, 4, 1, 3", "4, 4, 1, 3"),
        ("4, 1, 3, 4", "4, 1, 3, 4"),
        ("4, 4, 4, 1, 2", "4, 4, 4, 1, 2"),
        ("4, 1, 2, 3", "4, 1, 2, 3"),
        ("Negative", "4, -2, 1, 3"),
        ("Empty list", ""),
    ]

    def put_example(value):
        entry.delete(0, "end")
        entry.insert(0, value)

    for label, value in example_values:
        ttk.Button(
            examples,
            text=label,
            style="Example.TButton",
            command=lambda sample=value: put_example(sample),
        ).pack(side="left", padx=3)

    status = tk.StringVar(value="Enter candle heights, then press Calculate.")
    status_label = tk.Label(page, textvariable=status, bg=BACKGROUND, fg=MUTED, font=("Segoe UI", 10))
    status_label.pack(anchor="w", pady=(12, 10))

    results = ttk.Frame(page, style="Card.TFrame", padding=18)
    results.pack(fill="x")
    ttk.Label(results, text="Results", style="CardTitle.TLabel").grid(row=0, column=0, columnspan=2, sticky="w", pady=(0, 12))

    max_text = tk.StringVar(value="—")
    count_text = tk.StringVar(value="—")
    symmetry_text = tk.StringVar(value="—")
    array_text = tk.StringVar(value="—")

    ttk.Label(results, text="Max height", background="white", foreground=MUTED).grid(row=1, column=0, sticky="w", padx=(0, 32), pady=4)
    ttk.Label(results, textvariable=max_text, style="Value.TLabel").grid(row=1, column=1, sticky="w", pady=4)
    ttk.Label(results, text="Tallest candles", background="white", foreground=MUTED).grid(row=2, column=0, sticky="w", padx=(0, 32), pady=4)
    ttk.Label(results, textvariable=count_text, style="Value.TLabel").grid(row=2, column=1, sticky="w", pady=4)
    ttk.Label(results, text="Already symmetric", background="white", foreground=MUTED).grid(row=3, column=0, sticky="w", padx=(0, 32), pady=4)
    ttk.Label(results, textvariable=symmetry_text, style="Value.TLabel").grid(row=3, column=1, sticky="w", pady=4)
    ttk.Label(results, text="Rearranged array", background="white", foreground=MUTED).grid(row=4, column=0, sticky="w", padx=(0, 32), pady=4)
    ttk.Label(results, textvariable=array_text, style="Value.TLabel").grid(row=4, column=1, sticky="w", pady=4)

    chart_card = ttk.Frame(page, style="Card.TFrame", padding=16)
    chart_card.pack(fill="both", expand=True, pady=(14, 0))
    ttk.Label(chart_card, text="Candle layout", style="CardTitle.TLabel").pack(anchor="w")
    chart = tk.Canvas(chart_card, height=180, bg="white", highlightthickness=0)
    chart.pack(fill="both", expand=True, pady=(8, 0))

    current_candles = []
    current_max = 1

    def calculate():
        nonlocal current_candles, current_max

        try:
            candles = []
            if entry.get().strip() != "":
                raw_values = entry.get().split(",")
                for value in raw_values:
                    number = float(value.strip())
                    if number.is_integer():
                        number = int(number)
                    candles.append(number)

            max_height, tallest_count, is_symmetric, rearranged = birthdayCakeCandles(candles)
            max_text.set(str(max_height))
            count_text.set(str(tallest_count))
            symmetry_text.set("Yes" if is_symmetric else "No")

            if is_symmetric:
                array_text.set("Already in place")
                status.set("The tallest candles are already symmetric.")
                status_label.configure(fg=GREEN)
                current_candles = candles
            elif rearranged is None:
                array_text.set("Not possible")
                status.set("Symmetry is impossible: an even number of candles has an odd number of tallest candles.")
                status_label.configure(fg=RED)
                current_candles = candles
            else:
                array_text.set(str(rearranged))
                status.set("A symmetric arrangement was created.")
                status_label.configure(fg=GREEN)
                current_candles = rearranged

            current_max = max_height
            draw_candles(chart, current_candles, current_max)

        except ValueError as error:
            max_text.set("—")
            count_text.set("—")
            symmetry_text.set("—")
            array_text.set("—")
            status.set(str(error))
            status_label.configure(fg=RED)
            chart.delete("all")

    ttk.Button(page, text="Calculate", style="Primary.TButton", command=calculate).pack(anchor="e", pady=(12, 0))
    chart.bind("<Configure>", lambda event: draw_candles(chart, current_candles, current_max) if current_candles else None)
    entry.bind("<Return>", lambda event: calculate())

    root.mainloop()


if __name__ == "__main__":
    start_app()
