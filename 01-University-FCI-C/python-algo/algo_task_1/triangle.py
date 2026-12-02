import math
import tkinter as tk


def merge_sort(numbers):
    """Sort numbers by splitting the list and merging the sorted parts."""
    if len(numbers) <= 1:
        return numbers

    middle = len(numbers) // 2
    left = merge_sort(numbers[:middle])
    right = merge_sort(numbers[middle:])

    result = []
    i = 0
    j = 0

    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1

    while i < len(left):
        result.append(left[i])
        i += 1
    while j < len(right):
        result.append(right[j])
        j += 1

    return result


def count_triangular_triplets(nums, start=None, end=None, return_triplets=False):
    """Count different groups of three positive sides that form triangles."""
    if not isinstance(nums, list):
        raise ValueError("Enter the numbers as a list.")

    for number in nums:
        if isinstance(number, bool) or not isinstance(number, (int, float)):
            raise ValueError("The list can contain numbers only.")
        if isinstance(number, float) and not math.isfinite(number):
            raise ValueError("NaN and infinity are not valid side lengths.")

    if start is None:
        start = 0
    if end is None:
        end = len(nums) - 1

    if not isinstance(start, int) or isinstance(start, bool):
        raise ValueError("Start index must be a whole number.")
    if not isinstance(end, int) or isinstance(end, bool):
        raise ValueError("End index must be a whole number.")
    if start < 0 or end < 0 or end >= len(nums) or start > end:
        raise ValueError("The selected range is not valid.")

    if end - start + 1 < 3:
        return (0, []) if return_triplets else 0

    # Copy the selected part, then sort the copy with our Merge Sort.
    sub = []
    for index in range(start, end + 1):
        sub.append(nums[index])
    sub = merge_sort(sub)

    count = 0
    triplets = []

    # The two smaller sides must add up to more than the largest side.
    for i in range(len(sub) - 2):
        if sub[i] <= 0 or (i > 0 and sub[i] == sub[i - 1]):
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

    return (count, triplets) if return_triplets else count


def run_gui():
    window = tk.Tk()
    window.title("Triangle Triplet Counter")
    window.geometry("700x620")
    window.configure(bg="#edf2f7")

    tk.Label(window, text="Triangle Triplet Counter", bg="#183153", fg="white",
             font=("Arial", 19, "bold"), pady=14).pack(fill="x")
    tk.Label(window, text="Enter side lengths separated by commas or spaces.",
             bg="#edf2f7", fg="#334155", font=("Arial", 10)).pack(pady=(14, 5))

    numbers_box = tk.Entry(window, font=("Arial", 12), width=55)
    numbers_box.pack(ipady=6, padx=20, fill="x")

    range_frame = tk.Frame(window, bg="#edf2f7")
    range_frame.pack(pady=10)
    tk.Label(range_frame, text="Start index:", bg="#edf2f7").grid(row=0, column=0)
    start_box = tk.Entry(range_frame, width=8)
    start_box.grid(row=0, column=1, padx=(5, 15))
    tk.Label(range_frame, text="End index:", bg="#edf2f7").grid(row=0, column=2)
    end_box = tk.Entry(range_frame, width=8)
    end_box.grid(row=0, column=3, padx=5)
    tk.Label(range_frame, text="(optional; indexes start at 0)", bg="#edf2f7").grid(row=0, column=4, padx=5)

    show_triplets = tk.BooleanVar(value=True)
    show_box = tk.Checkbutton(window, text="Show the triplets", variable=show_triplets,
                              bg="#edf2f7")
    show_box.pack()

    result_label = tk.Label(window, text="Triangle count: —", bg="white", fg="#183153",
                            font=("Arial", 15, "bold"), padx=12, pady=10)
    result_label.pack(fill="x", padx=20, pady=(8, 4))
    message_label = tk.Label(window, text="", bg="#edf2f7", fg="#475569")
    message_label.pack()
    result_box = tk.Listbox(window, height=8, font=("Consolas", 11))
    result_box.pack(fill="both", expand=True, padx=20, pady=8)

    def calculate():
        try:
            words = numbers_box.get().replace(",", " ").split()
            numbers = []
            for word in words:
                try:
                    number = int(word)
                except ValueError:
                    try:
                        number = float(word)
                    except ValueError:
                        raise ValueError("Enter numbers separated by commas or spaces.")
                numbers.append(number)
            if not numbers:
                raise ValueError("Enter some numbers first.")

            start_text = start_box.get().strip()
            end_text = end_box.get().strip()
            try:
                start = int(start_text) if start_text else None
                end = int(end_text) if end_text else None
            except ValueError:
                raise ValueError("Indexes must be whole numbers.")

            result = count_triangular_triplets(numbers, start, end, show_triplets.get())
            if show_triplets.get():
                count, triplets = result
            else:
                count, triplets = result, []

            result_label.config(text=f"Triangle count: {count}")
            result_box.delete(0, "end")
            for triplet in triplets:
                result_box.insert("end", str(triplet))
            message_label.config(text="Count only: the result is one number." if not show_triplets.get() else "")
        except ValueError as error:
            result_label.config(text="Triangle count: —")
            result_box.delete(0, "end")
            message_label.config(text=str(error), fg="#b91c1c")

    def load_example(numbers, start=None, end=None, show=True):
        numbers_box.delete(0, "end")
        numbers_box.insert(0, ", ".join(str(number) for number in numbers))
        start_box.delete(0, "end")
        end_box.delete(0, "end")
        if start is not None:
            start_box.insert(0, str(start))
        if end is not None:
            end_box.insert(0, str(end))
        if show:
            show_box.select()
        else:
            show_box.deselect()
        message_label.config(text="Example loaded. Press Calculate.", fg="#475569")

    tk.Button(window, text="Calculate", command=calculate, bg="#2563eb", fg="white",
              font=("Arial", 10, "bold"), padx=16, pady=6).pack(pady=5)

    # These buttons make the required examples easy to try in the GUI.
    examples = [
        ("Example 1", [10, 50, 1], None, None, True),
        ("Corrected", [10, 2, 5, 16, 8, 20], None, None, True),
        ("Raw", [10, 2, 5, 1, 8, 20], None, None, True),
        ("Custom range", [3, 4, 5, 10, 12], 0, 2, True),
        ("Duplicates", [5, 5, 5, 5, 8], None, None, True),
        ("Negative / zero", [-1, 0, 2, 3, 4], None, None, True),
        ("Under 3", [4, 5], None, None, True),
        ("Invalid range", [3, 4, 5], 2, 1, True),
        ("Count only (5)", [3, 4, 5, 6, 10], None, None, False),
    ]
    examples_frame = tk.Frame(window, bg="#edf2f7")
    examples_frame.pack(pady=(4, 12))
    for index, (name, values, start, end, show) in enumerate(examples):
        tk.Button(examples_frame, text=name,
                  command=lambda v=values, s=start, e=end, t=show: load_example(v, s, e, t)
                  ).grid(row=index // 5, column=index % 5, padx=3, pady=3)

    window.mainloop()


if __name__ == "__main__":
    run_gui()
