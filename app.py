"""EVA Investment Calculator: user interface."""

import customtkinter as ctk

from pathlib import Path
from PIL import Image
from decimal import Decimal
from calculator import build_schedule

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
}

FONT_FAMILY = "Intel One Mono"
ASSETS = Path(__file__).parent / "assets"

def create_field(parent, label_text, placeholder):
    """Create a label with a rounded entry below it. Return the entry."""
    label = ctk.CTkLabel(
        parent,
        text=label_text,
        font=ctk.CTkFont(family=FONT_FAMILY, size=15, weight="bold"),
        text_color=COLORS["label_text"],
    )
    label.pack(anchor="w", padx=24, pady=(16, 2))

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
    return entry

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
amount_entry = create_field(input_panel, "Initial amount ($)", "e.g. 1,000.00")
rate_entry = create_field(input_panel, "Interest rate (%)", "e.g. 5")
years_entry = create_field(input_panel, "Years", "e.g. 10")

# ----- Button actions -----
def clear_fields():
    """Erase everything the user typed in the three fields."""
    for entry in (amount_entry, rate_entry, years_entry):
        entry.delete(0, "end")
    window.focus()

    # Reset the card to the empty state.
    balance_value.configure(text="$0.00")
    balance_hint.configure(text="Enter your values and press Calculate")


def on_calculate():
    """Read the fields, run the calculation and show the result."""
    # Read the text from the fields and convert it to numbers
    initial_amount = Decimal(amount_entry.get().replace(",", ""))
    rate_percent = Decimal(rate_entry.get().replace(",", ""))
    years = int(years_entry.get())

    # Ask calculator.py to do the math
    schedule = build_schedule(initial_amount, rate_percent, years)

    # Get the numbers we want to show
    final_balance = schedule[-1]["end_balance"]
    total_interest = final_balance - schedule[0]["start_balance"]

    # Update the card on the screen
    balance_value.configure(text=f"${final_balance:,.2f}")
    balance_hint.configure(text=f"Total interest earned: ${total_interest:,.2f}")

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

# Keep the window open and listening for clicks
window.mainloop()

