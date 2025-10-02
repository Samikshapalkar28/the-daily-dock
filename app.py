import streamlit as st
from streamlit_option_menu import option_menu
import os

# Import page functions from the views directory
from views import todo, notes, expenses, journal

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="Productivity Hub",
    page_icon="📌",
    layout="wide", # Changed to wide for better dashboard layout
    initial_sidebar_state="expanded",
)

# --- DIRECTORY SETUP ---
# Create data directories if they don't exist
if not os.path.exists("data"):
    os.makedirs("data")
if not os.path.exists("data/todo"):
    os.makedirs("data/todo")
if not os.path.exists("data/notes"):
    os.makedirs("data/notes")
if not os.path.exists("data/expenses"):
    os.makedirs("data/expenses")
if not os.path.exists("data/journal"):
    os.makedirs("data/journal")


# --- SIDEBAR NAVIGATION ---
with st.sidebar:
    st.title("Productivity Hub")
    selected = option_menu(
        menu_title=None, # Removed menu_title
        options=["To-Do List", "Notes", "Expense Tracker", "Journal"],
        icons=["check2-square", "sticky", "cash-coin", "book"],
        menu_icon="cast",
        default_index=2, # Default to expense tracker
    )

# --- PAGE ROUTING ---
if selected == "To-Do List":
    todo.run_todo_app()
elif selected == "Notes":
    notes.run_notes_app()
elif selected == "Expense Tracker":
    expenses.run_expenses_app()
elif selected == "Journal":
    journal.run_journal_app()