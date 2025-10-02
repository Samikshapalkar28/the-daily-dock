import streamlit as st
import json
import os
from datetime import datetime

# --- FILE PATH ---
JOURNAL_FILE = "data/journal/journal.json"

# --- HELPER FUNCTIONS ---
def load_journal():
    """Loads journal entries from the JSON file."""
    if not os.path.exists(JOURNAL_FILE):
        return {}
    try:
        with open(JOURNAL_FILE, "r") as f:
            return json.load(f)
    except (json.JSONDecodeError, FileNotFoundError):
        return {}

def save_journal(journal_data):
    """Saves journal entries to the JSON file."""
    with open(JOURNAL_FILE, "w") as f:
        json.dump(journal_data, f, indent=4)

def run_journal_app():
    """Main function to run the Journal page."""
    st.title("📖 Personal Journal / Day Review")
    st.write("Reflect on your day, track your mood, and document your learnings.")

    journal_data = load_journal()

    # --- TABS FOR ACTIONS ---
    tab1, tab2 = st.tabs(["New Entry", "View Past Entries"])

    # --- NEW ENTRY TAB ---
    with tab1:
        st.header(f"Journal Entry for {datetime.today().strftime('%Y-%m-%d')}")
        
        today_str = datetime.today().strftime("%Y-%m-%d")
        
        # Check if an entry for today already exists
        today_entry = journal_data.get(today_str, {})
        
        with st.form("journal_form", clear_on_submit=False):
            goal = st.text_input("What was your main goal for today?", value=today_entry.get("goal", ""))
            learned = st.text_area("What did you learn today?", value=today_entry.get("learned", ""), height=150)
            mood = st.select_slider(
                "How was your mood today?",
                options=["😞", "😐", "😊", "😄", "🚀"],
                value=today_entry.get("mood", "😊")
            )
            submitted = st.form_submit_button("Save Entry")

            if submitted:
                new_entry = {
                    "goal": goal,
                    "learned": learned,
                    "mood": mood,
                }
                journal_data[today_str] = new_entry
                save_journal(journal_data)
                st.success("Journal entry saved successfully!")

    # --- VIEW PAST ENTRIES TAB ---
    with tab2:
        st.header("Past Journal Entries")
        
        if not journal_data:
            st.info("You have no past journal entries.")
        else:
            # Sort dates in descending order
            sorted_dates = sorted(journal_data.keys(), reverse=True)
            selected_date = st.selectbox("Select a date to view", sorted_dates)

            if selected_date:
                entry = journal_data[selected_date]
                st.subheader(f"Entry for: {selected_date}")
                st.markdown(f"**Mood:** {entry.get('mood', 'N/A')}")
                st.markdown(f"**Main Goal:**")
                st.info(entry.get('goal', 'Not specified.'))
                st.markdown(f"**Learned:**")
                st.success(entry.get('learned', 'Not specified.'))