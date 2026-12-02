import re
import tkinter as tk
from tkinter import ttk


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
    root.geometry("900x760")
    root.minsize(760, 680)
    root.configure(bg="#f3f6fb")

    style = ttk.Style(root)
    style.theme_use("clam")
    style.configure("TFrame", background="#f3f6fb")
    style.configure("Panel.TFrame", background="#ffffff")
    style.configure("TLabel", background="#f3f6fb", foreground="#1b263b", font=("Segoe UI", 10))
    style.configure("Panel.TLabel", background="#ffffff", foreground="#1b263b", font=("Segoe UI", 10))
    style.configure("Muted.TLabel", background="#f3f6fb", foreground="#64748b", font=("Segoe UI", 9))
    style.configure("PanelMuted.TLabel", background="#ffffff", foreground="#64748b", font=("Segoe UI", 9))
    style.configure("Title.TLabel", background="#14213d", foreground="#ffffff", font=("Segoe UI", 22, "bold"))
    style.configure("Subtitle.TLabel", background="#14213d", foreground="#dbe4f0", font=("Segoe UI", 10))
    style.configure("Count.TLabel", background="#ffffff", foreground="#2563eb", font=("Segoe UI", 32, "bold"))
    style.configure("Accent.TButton", font=("Segoe UI", 10, "bold"), padding=(16, 10),
                    background="#2563eb", foreground="#ffffff")
    style.map("Accent.TButton", background=[("active", "#1d4ed8")])
    style.configure("Small.TButton", font=("Segoe UI", 9), padding=(10, 6))
    style.configure("Treeview", font=("Segoe UI", 10), rowheight=28,
                    background="#ffffff", fieldbackground="#ffffff")
    style.configure("Treeview.Heading", font=("Segoe UI", 9, "bold"), background="#eaf0f8")

    header = tk.Frame(root, bg="#14213d", padx=30, pady=22)
    header.pack(fill="x")
    ttk.Label(header, text="Triangle Triplet Analyzer", style="Title.TLabel").pack(anchor="w")
    ttk.Label(
        header,
        text="Find unique groups of three side lengths that can form a triangle.",
        style="Subtitle.TLabel",
    ).pack(anchor="w", pady=(4, 0))

    content = ttk.Frame(root, padding=(26, 20))
    content.pack(fill="both", expand=True)

    input_panel = ttk.Frame(content, style="Panel.TFrame", padding=18)
    input_panel.pack(fill="x")
    ttk.Label(input_panel, text="Input numbers", style="Panel.TLabel",
              font=("Segoe UI", 13, "bold")).pack(anchor="w")
    ttk.Label(input_panel, text="Enter values separated by commas or spaces.",
              style="PanelMuted.TLabel").pack(anchor="w", pady=(3, 10))

    numbers_box = tk.Text(input_panel, height=3, wrap="word", font=("Consolas", 12),
                          relief="solid", bd=1, padx=10, pady=8,
                          bg="#fbfdff", fg="#1b263b", insertbackground="#1b263b")
    numbers_box.pack(fill="x")

    range_row = ttk.Frame(input_panel, style="Panel.TFrame")
    range_row.pack(fill="x", pady=(14, 8))
    ttk.Label(range_row, text="Start index (optional)", style="Panel.TLabel").grid(row=0, column=0, sticky="w")
    ttk.Label(range_row, text="End index (optional)", style="Panel.TLabel").grid(row=0, column=1, sticky="w", padx=(14, 0))
    start_entry = ttk.Entry(range_row, width=15)
    end_entry = ttk.Entry(range_row, width=15)
    start_entry.grid(row=1, column=0, sticky="w", pady=(4, 0))
    end_entry.grid(row=1, column=1, sticky="w", padx=(14, 0), pady=(4, 0))
    ttk.Label(range_row, text="Indexes start at 0. Leave both blank to use the full list.",
              style="PanelMuted.TLabel").grid(row=1, column=2, sticky="w", padx=(18, 0))

    show_triplets = tk.BooleanVar(value=True)
    ttk.Checkbutton(input_panel, text="Show the valid triplets", variable=show_triplets).pack(anchor="w", pady=(5, 14))

    button_row = ttk.Frame(input_panel, style="Panel.TFrame")
    button_row.pack(fill="x")
    status_label = ttk.Label(button_row, text="Choose an example or enter your own numbers.",
                             style="PanelMuted.TLabel")
    status_label.pack(side="left", fill="x", expand=True)

    result_row = ttk.Frame(content)
    result_row.pack(fill="x", pady=(16, 12))
    count_card = ttk.Frame(result_row, style="Panel.TFrame", padding=(18, 12))
    count_card.pack(side="left", fill="both", expand=True, padx=(0, 8))
    ttk.Label(count_card, text="UNIQUE TRIANGLES", style="PanelMuted.TLabel",
              font=("Segoe UI", 9, "bold")).pack(anchor="w")
    count_label = ttk.Label(count_card, text="—", style="Count.TLabel")
    count_label.pack(anchor="w", pady=(3, 0))

    result_panel = ttk.Frame(content, style="Panel.TFrame", padding=18)
    result_panel.pack(fill="both", expand=True)
    ttk.Label(result_panel, text="Valid triplets", style="Panel.TLabel",
              font=("Segoe UI", 13, "bold")).pack(anchor="w")
    ttk.Label(result_panel, text="Each row lists the three side lengths in ascending order.",
              style="PanelMuted.TLabel").pack(anchor="w", pady=(3, 10))

    table_frame = ttk.Frame(result_panel, style="Panel.TFrame")
    table_frame.pack(fill="both", expand=True)
    table = ttk.Treeview(table_frame, columns=("a", "b", "c"), show="headings", height=7)
    table.heading("a", text="Side 1")
    table.heading("b", text="Side 2")
    table.heading("c", text="Side 3")
    table.column("a", anchor="center", width=120)
    table.column("b", anchor="center", width=120)
    table.column("c", anchor="center", width=120)
    table.pack(side="left", fill="both", expand=True)
    scrollbar = ttk.Scrollbar(table_frame, orient="vertical", command=table.yview)
    scrollbar.pack(side="right", fill="y")
    table.configure(yscrollcommand=scrollbar.set)

    def parse_numbers():
        raw_text = numbers_box.get("1.0", "end").strip()
        if not raw_text:
            raise ValueError("Enter at least one number.")

        values = []
        for item in re.split(r"[,\s]+", raw_text):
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
            start = int(start_text) if start_text else None
            end = int(end_text) if end_text else None

            result = count_triangular_triplets(
                values, start=start, end=end, return_triplets=show_triplets.get()
            )
            if show_triplets.get():
                count, triplets = result
            else:
                count = result
                triplets = []

            for row in table.get_children():
                table.delete(row)
            for triplet in triplets:
                table.insert("", "end", values=triplet)

            count_label.config(text=str(count))
            if not show_triplets.get():
                status_label.config(text="Count only: the function returned an integer.", foreground="#64748b")
            elif count == 0:
                status_label.config(text="No valid triangle triplets were found.", foreground="#64748b")
            else:
                status_label.config(text=f"Found {count} unique triangle triplet(s).", foreground="#15803d")
        except ValueError as error:
            count_label.config(text="—")
            for row in table.get_children():
                table.delete(row)
            status_label.config(text=str(error), foreground="#b91c1c")

    def load_example(values):
        numbers_box.delete("1.0", "end")
        numbers_box.insert("1.0", ", ".join(str(value) for value in values))
        start_entry.delete(0, "end")
        end_entry.delete(0, "end")
        status_label.config(text="Example loaded. Select Calculate to see the result.", foreground="#64748b")

    def load_count_only_example():
        load_example([3, 4, 5, 6, 10])
        show_triplets.set(False)

    def clear_form():
        numbers_box.delete("1.0", "end")
        start_entry.delete(0, "end")
        end_entry.delete(0, "end")
        count_label.config(text="—")
        status_label.config(text="Choose an example or enter your own numbers.", foreground="#64748b")
        for row in table.get_children():
            table.delete(row)

    ttk.Button(button_row, text="Calculate", style="Accent.TButton", command=calculate).pack(side="right")
    ttk.Button(button_row, text="Clear", style="Small.TButton", command=clear_form).pack(side="right", padx=(0, 8))

    examples = ttk.Frame(content)
    examples.pack(fill="x", pady=(2, 0))
    ttk.Label(examples, text="QUICK EXAMPLES", style="Muted.TLabel",
              font=("Segoe UI", 9, "bold")).pack(side="left", padx=(0, 10))
    for label, values in (
        ("Example 1", [10, 50, 1]),
        ("Corrected", [10, 2, 5, 16, 8, 20]),
        ("Raw", [10, 2, 5, 1, 8, 20]),
        ("Duplicates", [5, 5, 5, 5, 8]),
        ("Negative / zero", [-1, 0, 2, 3, 4]),
    ):
        ttk.Button(examples, text=label, style="Small.TButton",
                   command=lambda sample=values: load_example(sample)).pack(side="left", padx=(0, 6))
    ttk.Button(examples, text="Count only (5)", style="Small.TButton",
               command=load_count_only_example).pack(side="left", padx=(0, 6))

    root.mainloop()


if __name__ == "__main__":
    run_gui()
