"""EVA Investment Calculator: user interface."""

import customtkinter as ctk

from pathlib import Path
from PIL import Image
from decimal import Decimal, InvalidOperation
from calculator import build_schedule, MAX_AMOUNT, MAX_RATE, MAX_YEARS

# Colors from the FIGMA design (EVA Window)
COLORS = {
    "window_bg": "#3F190E",
    "input_panel": "#CBB99D",
    "field_bg": "#E8DFCF",
    "results_panel": "#366B5D",
    "balance_card": "#B7BDA9",
    "receipt_bg": "#F5F0E6",
    "clear_btn": "#9F1F16",
    "calc_btn": "#366B5D",
    "label_text": "#243F38",
    "balance_text": "#243026",
    "receipt_text": "#2B2B2B",
    "placeholder_text": "#6B5F4D",
    "field_text": "#2B2B2B",
    "clear_btn_hover": "#7F1912",
    "calc_btn_hover": "#2B564A",
    "error": "#9F1F16",
    "receipt_border": "#908D88",
}

FONT_FAMILY = "Intel One Mono"
RECEIPT_WIDTH = 44
EMPTY_RECEIPT = (
        "EVA · INVESTMENT REPORT\n\n\n"
    + "Your report will print here.".center(RECEIPT_WIDTH)
)
ASSETS = Path(__file__).parent / "assets"

def create_field(parent, label_text, placeholder):
    """Create a label, a rounded entry and an error message below it."""
    label = ctk.CTkLabel(
        parent,
        text=label_text,
        font=ctk.CTkFont(family=FONT_FAMILY, size=15, weight="bold"),
        text_color=COLORS["label_text"],
    )
    label.pack(anchor="w", padx=24, pady=(6, 2))

    entry = ctk.CTkEntry(
        parent,
        width=352,
        height=40,
        corner_radius=20,
        fg_color=COLORS["field_bg"],
        text_color=COLORS["field_text"],
        border_width=0,
        placeholder_text=placeholder,
        placeholder_text_color=COLORS["placeholder_text"],
        font=ctk.CTkFont(family=FONT_FAMILY, size=15),
    )
    entry.pack(padx=24)

    # An empty label that will show the error message
    error_label = ctk.CTkLabel(
        parent,
        text="",
        height=18,
        font=ctk.CTkFont(family=FONT_FAMILY, size=13),
        text_color=COLORS["error"],
    )
    error_label.pack(anchor="w", padx=40)

    return entry, error_label

# Create the main window
window = ctk.CTk()
window.title("EVA Investment Calculator")
window.geometry("1000x640")
window.resizable(False, False)
window.configure(fg_color=COLORS["window_bg"])

# ----- Input Panel (left) -----
input_panel = ctk.CTkFrame(
    window,
    width=400,
    height=576,
    corner_radius=20,
    fg_color=COLORS["input_panel"],
)
input_panel.place(x=32, y=32)
input_panel.pack_propagate(False)

# Logo
logo_image = ctk.CTkImage(
    light_image=Image.open(ASSETS / "eva_logo.png"),
    size=(56, 56)
)

logo = ctk.CTkLabel(input_panel, image=logo_image, text="")
logo.pack(pady=(24, 4))

# Title
title = ctk.CTkLabel(
    input_panel,
    text="EVA",
    font=ctk.CTkFont(family=FONT_FAMILY,size=24, weight="bold"),
    text_color="black",
)
title.pack()

# Subtitle
subtitle = ctk.CTkLabel(
    input_panel,
    text="Investment Calculator",
    font=ctk.CTkFont(family=FONT_FAMILY,size=13),
    text_color="black",
)
subtitle.pack()

# ------ Input Fields -----
amount_entry, amount_error = create_field(input_panel, "Initial amount ($)", "e.g. 1,000.00")
rate_entry, rate_error = create_field(input_panel, "Interest rate (%)", "e.g. 5")
years_entry, years_error = create_field(input_panel, "Years", "e.g. 10")

# ----- Button actions -----
def parse_decimal(text):
    """Turn typed text into a decimal or return none"""
    try:
        value = Decimal(text.replace(",", ""))
    except InvalidOperation:
        return None
    if not value.is_finite(): # blocks sneaky inputs
        return None
    return value

def parse_whole_number(text):
    """Turn typed text into a whole number or return none"""
    try:
        return int(text)
    except ValueError:
        return None

def show_field_error(entry, error_label, message):
    """Paint a field red and show message below it (Figma: EVA Error)."""
    entry.configure(
        border_width=1,
        border_color=COLORS["error"],
        fg_color=COLORS["input_panel"],
    )
    error_label.configure(text=message)

def clear_field_error(entry, error_label):
    """Return a field to its normal look"""
    entry.configure(border_width=0, fg_color=COLORS["field_bg"])
    error_label.configure(text="")

def show_receipt(text):
    """Replace everything on the receipt with a new text"""
    receipt_box.configure(state="normal")
    receipt_box.delete("1.0", "end")
    receipt_box.insert("1.0", text)
    receipt_box.configure(state="disabled")


def build_receipt_text(schedule, total_interest):
    """Turn the yearly schedule into the receipt text (Figma: EVA Result)."""
    lines = []
    lines.append("EVA · INVESTMENT REPORT")
    lines.append("")
    lines.append(f"{'YEAR':<4} {'START':>13} {'INTEREST':>11} {'END':>13}")

    for row in schedule:
        lines.append(
            f"{row['year']:>4} "
            f"${row['start_balance']:>12,.2f} "
            f"${row['interest']:>10,.2f} "
            f"${row['end_balance']:>12,.2f}"
        )

    lines.append("- " * (RECEIPT_WIDTH // 2))
    total_text = f"${total_interest:,.2f}"
    lines.append(f"TOTAL INTEREST" + total_text.rjust(RECEIPT_WIDTH - 14))

    lines.append("")
    lines.append("THANK YOU FOR INVESTING ✦".center(RECEIPT_WIDTH))
    
    return "\n".join(lines)

def clear_fields(Event=None):
    """Reset the whole screen to the empty state"""
    # Remove error marks
    clear_field_error(amount_entry, amount_error)
    clear_field_error(rate_entry, rate_error)
    clear_field_error(years_entry, years_error)

    # Erase what the user typed
    for entry in (amount_entry, rate_entry, years_entry):
        entry.delete(0, "end")
    window.focus()

    # Reset the card to the empty state.
    balance_value.configure(text="$0.00")
    balance_hint.configure(text="Enter your values and press Calculate")

    show_receipt(EMPTY_RECEIPT)

def on_calculate(event=None):
    """Check the fields, then calculate and show the result."""
    #  1. Start clean: remove error marks from a previous attempt
    clear_field_error(amount_entry, amount_error)
    clear_field_error(rate_entry, rate_error)
    clear_field_error(years_entry, years_error)

    # 2. Try to read the numbers (None means "not a valid number")
    initial_amount = parse_decimal(amount_entry.get())
    rate_percent = parse_decimal(rate_entry.get())
    years = parse_whole_number(years_entry.get())

    # 3. Check each field and mark the ones with problems
    has_error = False

    if initial_amount is None:
        show_field_error(amount_entry, amount_error, "Please enter a valid number")
        has_error = True
    elif initial_amount <= 0 or initial_amount > MAX_AMOUNT:
        show_field_error(amount_entry, amount_error, "Must be more than 0, up to 1 billion")
        has_error = True

    if rate_percent is None:
        show_field_error(rate_entry, rate_error, "Please enter a valid number")
        has_error = True
    elif rate_percent <= 0 or rate_percent > MAX_RATE:
        show_field_error(rate_entry, rate_error, "Must be more than 0, up to 100")
        has_error = True

    if years is None:
        show_field_error(years_entry, years_error, "Please enter a whole number")
        has_error = True
    elif years < 1 or years > MAX_YEARS:
        show_field_error(years_entry, years_error, "Must be from 1 to 100")
        has_error = True

    # 4. If anything is wrong, show the error card and stop here
    if has_error:
        balance_value.configure(text="$0.00")
        balance_hint.configure(text="Check the highlighted field and try again.")
        return

    # 5. Everything is valid: do the math and show the result
    schedule = build_schedule(initial_amount, rate_percent, years)
    final_balance = schedule[-1]["end_balance"]
    total_interest = final_balance - schedule[0]["start_balance"]

    balance_value.configure(text=f"${final_balance:,.2f}")
    balance_hint.configure(text=f"Total interest earned: ${total_interest:,.2f}")

    show_receipt(build_receipt_text(schedule, total_interest))

# ----- Buttons -----
button_row = ctk.CTkFrame(input_panel, fg_color="transparent")
button_row.pack(anchor="w", padx=24, pady=(32, 0))

clear_button = ctk.CTkButton(
    button_row,
    text="CLEAR",
    width=120,
    height=48,
    corner_radius=20,
    fg_color=COLORS["clear_btn"],
    hover_color=COLORS["clear_btn_hover"],
    text_color="white",
    font=ctk.CTkFont(family=FONT_FAMILY, size=16, weight="bold"),
    command=clear_fields,
)
clear_button.pack(side="left")

window.bind("<Escape>", clear_fields) 

# Button Calculate
calculate_button = ctk.CTkButton(
    button_row,
    text="CALCULATE",
    width=216,
    height=48,
    corner_radius=20,
    fg_color=COLORS["calc_btn"],
    hover_color=COLORS["calc_btn_hover"],
    text_color="white",
    font=ctk.CTkFont(family=FONT_FAMILY, size=16, weight="bold"),
    command=on_calculate,
)
calculate_button.pack(side="left", padx=(16, 0))

# Keyboard shortcut: pressing Enter will trigger the calculation
window.bind("<Return>", on_calculate)
window.bind("<KP_Enter>", on_calculate)  # keypad enter key

# ----- Results Panel (right) -----
results_panel = ctk.CTkFrame(
    window,
    width=512,
    height=576,
    corner_radius=20,
    fg_color=COLORS["results_panel"],
)
results_panel.place(x=456, y=32)
results_panel.pack_propagate(False)

# Balance Card
balance_card = ctk.CTkFrame(
    results_panel,
    width=464,
    height=104,
    corner_radius=20,
    fg_color=COLORS["balance_card"],
)
balance_card.place(x=24, y=24)
balance_card.pack_propagate(False)

balance_label = ctk.CTkLabel(
    balance_card,
    text="FINAL BALANCE",
    height=20,
    font=ctk.CTkFont(family=FONT_FAMILY, size=14, weight="bold"),
    text_color=COLORS["balance_text"],
)
balance_label.pack(anchor="w", padx=24, pady=(10, 0))

balance_value = ctk.CTkLabel(
    balance_card,
    text="$0.00",
    height=40,
    font=ctk.CTkFont(family=FONT_FAMILY, size=32, weight="bold"),
    text_color=COLORS["balance_text"],
)
balance_value.pack(anchor="w", padx=24)

balance_hint = ctk.CTkLabel(
    balance_card,
    text="Enter your values and press Calculate",
    height=20,
    font=ctk.CTkFont(family=FONT_FAMILY, size=14),
    text_color=COLORS["balance_text"],
)
balance_hint.pack(anchor="w", padx=24)

# Receipt Background
receipt_bg = ctk.CTkFrame(
    results_panel,
    width=464,
    height=408,
    corner_radius=0,
    fg_color=COLORS["receipt_bg"],
)
receipt_bg.place(x=24, y=144)
receipt_bg.pack_propagate(False)
receipt_box = ctk.CTkTextbox(
    receipt_bg,
    width=430,
    height=368,
    corner_radius=0,
    fg_color=COLORS["receipt_bg"],
    text_color=COLORS["receipt_text"],
    border_width=1,
    border_spacing=12,
    border_color=COLORS["receipt_border"],
    font=ctk.CTkFont(family=FONT_FAMILY, size=14, weight="bold"),
    wrap="none",
)
receipt_box.place(x=17, y=20)
show_receipt(EMPTY_RECEIPT)

# Keep the window open and listening for clicks
window.mainloop()

