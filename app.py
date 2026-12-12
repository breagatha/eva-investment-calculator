"""EVA Investment Calculator: user interface."""

import customtkinter as ctk

from pathlib import Path
from PIL import Image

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

