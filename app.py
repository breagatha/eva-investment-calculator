"""EVA Investment Calculator: user interface."""

import customtkinter as ctk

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
}

# Create the main window
window = ctk.CTk()
window.title("EVA Investment Calculator")
window.geometry("1000x640")
window.resizable(False, False)
window.configure(fg_color=COLORS["window_bg"])

# Keep the window open and listening for clicks
window.mainloop()