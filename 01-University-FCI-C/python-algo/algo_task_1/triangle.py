import tkinter as tk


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


def run_gui():
    root = tk.Tk()
    root.title("Triangle Triplet Analyzer")
    root.geometry("760x690")
    root.configure(bg="#eef2f7")

    header = tk.Frame(root, bg="#183153", padx=24, pady=18)
    header.pack(fill="x")
    tk.Label(header, text="Triangle Triplet Analyzer", bg="#183153", fg="white",
             font=("Arial", 20, "bold")).pack(anchor="w")
    tk.Label(header, text="Find groups of side lengths that form triangles.",
             bg="#183153", fg="#dbeafe", font=("Arial", 10)).pack(anchor="w", pady=(4, 0))

    body = tk.Frame(root, bg="#eef2f7", padx=24, pady=18)
    body.pack(fill="both", expand=True)

    input_panel = tk.Frame(body, bg="white", padx=16, pady=14)
    input_panel.pack(fill="x")
    tk.Label(input_panel, text="Numbers", bg="white", fg="#183153",
             font=("Arial", 12, "bold")).pack(anchor="w")
    tk.Label(input_panel, text="Separate values with commas or spaces.",
             bg="white", fg="#64748b").pack(anchor="w", pady=(2, 8))

    numbers_box = tk.Text(input_panel, height=2, font=("Consolas", 12), wrap="word",
                          bd=1, relief="solid", padx=8, pady=6)
    numbers_box.pack(fill="x")

    range_row = tk.Frame(input_panel, bg="white")
    range_row.pack(anchor="w", pady=10)
    tk.Label(range_row, text="Start index:", bg="white").grid(row=0, column=0, sticky="w")
    start_entry = tk.Entry(range_row, width=8)
    start_entry.grid(row=0, column=1, padx=(5, 14))
    tk.Label(range_row, text="End index:", bg="white").grid(row=0, column=2, sticky="w")
    end_entry = tk.Entry(range_row, width=8)
    end_entry.grid(row=0, column=3, padx=(5, 10))
    tk.Label(range_row, text="(optional, indexes start at 0)", bg="white", fg="#64748b").grid(row=0, column=4)

    show_triplets = tk.BooleanVar(value=True)
    tk.Checkbutton(input_panel, text="Show valid triplets", variable=show_triplets,
                   bg="white", activebackground="white").pack(anchor="w", pady=(0, 10))

    results_panel = tk.Frame(body, bg="white", padx=16, pady=14)
    results_panel.pack(fill="both", expand=True, pady=(14, 0))
    tk.Label(results_panel, text="Result", bg="white", fg="#183153",
             font=("Arial", 12, "bold")).pack(anchor="w")
    count_label = tk.Label(results_panel, text="Triangle count: —", bg="white", fg="#2563eb",
                           font=("Arial", 18, "bold"))
    count_label.pack(anchor="w", pady=(8, 4))
    status_label = tk.Label(results_panel, text="Enter numbers and press Calculate.",
                            bg="white", fg="#64748b", anchor="w")
    status_label.pack(fill="x", pady=(0, 8))
    triplets_box = tk.Listbox(results_panel, height=8, font=("Consolas", 11),
                              bd=1, relief="solid", activestyle="none")
    triplets_box.pack(fill="both", expand=True)

    def parse_numbers():
        raw_text = numbers_box.get("1.0", "end").strip()
        if not raw_text:
            raise ValueError("Enter at least one number.")

        values = []
        for item in raw_text.replace(",", " ").split():
            try:
                value = int(item)
            except ValueError:
                try:
                    value = float(item)
                except ValueError:
                    raise ValueError("Use numbers separated by commas or spaces.")
            values.append(value)
        return values

    def calculate():
        try:
            values = parse_numbers()
            start_text = start_entry.get().strip()
            end_text = end_entry.get().strip()
            try:
                start = int(start_text) if start_text else None
                end = int(end_text) if end_text else None
            except ValueError:
                raise ValueError("Start and end indexes must be whole numbers.")

            result = count_triangular_triplets(
                values, start=start, end=end, return_triplets=show_triplets.get()
            )
            if show_triplets.get():
                count, triplets = result
            else:
                count = result
                triplets = []

            triplets_box.delete(0, "end")
            for triplet in triplets:
                triplets_box.insert("end", str(triplet))

            count_label.config(text=f"Triangle count: {count}")
            if not show_triplets.get():
                status_label.config(text="Count only: the function returned an integer.", fg="#64748b")
            elif count == 0:
                status_label.config(text="No valid triangle triplets were found.", fg="#64748b")
            else:
                status_label.config(text=f"Found {count} unique triangle triplet(s).", fg="#15803d")
        except ValueError as error:
            count_label.config(text="Triangle count: —")
            triplets_box.delete(0, "end")
            status_label.config(text=str(error), fg="#b91c1c")

    def load_example(values):
        numbers_box.delete("1.0", "end")
        numbers_box.insert("1.0", ", ".join(str(value) for value in values))
        start_entry.delete(0, "end")
        end_entry.delete(0, "end")
        status_label.config(text="Example loaded. Press Calculate to see the result.", fg="#64748b")

    def load_count_only_example():
        load_example([3, 4, 5, 6, 10])
        show_triplets.set(False)

    def clear_form():
        numbers_box.delete("1.0", "end")
        start_entry.delete(0, "end")
        end_entry.delete(0, "end")
        count_label.config(text="Triangle count: —")
        status_label.config(text="Enter numbers and press Calculate.", fg="#64748b")
        triplets_box.delete(0, "end")

    button_row = tk.Frame(input_panel, bg="white")
    button_row.pack(fill="x")
    tk.Button(button_row, text="Calculate", command=calculate, bg="#2563eb", fg="white",
              activebackground="#1d4ed8", activeforeground="white", relief="flat",
              padx=18, pady=8, font=("Arial", 10, "bold")).pack(side="left")
    tk.Button(button_row, text="Clear", command=clear_form, padx=14, pady=7).pack(side="left", padx=8)

    examples = tk.Frame(body, bg="#eef2f7")
    examples.pack(fill="x", pady=(12, 0))
    tk.Label(examples, text="Examples:", bg="#eef2f7", fg="#183153",
             font=("Arial", 9, "bold")).pack(side="left", padx=(0, 6))
    for label, values in (
        ("Example 1", [10, 50, 1]),
        ("Corrected", [10, 2, 5, 16, 8, 20]),
        ("Raw", [10, 2, 5, 1, 8, 20]),
        ("Duplicates", [5, 5, 5, 5, 8]),
        ("Negative / zero", [-1, 0, 2, 3, 4]),
    ):
        tk.Button(examples, text=label, command=lambda sample=values: load_example(sample),
                  padx=7, pady=4).pack(side="left", padx=3)
    tk.Button(examples, text="Count only (5)", command=load_count_only_example,
              padx=7, pady=4).pack(side="left", padx=3)

    root.mainloop()


if __name__ == "__main__":
    run_gui()
