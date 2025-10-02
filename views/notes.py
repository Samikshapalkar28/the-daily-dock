import streamlit as st
import os

# --- FILE PATH ---
NOTES_DIR = "data/notes/"

# --- HELPER FUNCTIONS ---

def ensure_notes_dir():
    """Ensures the notes directory exists."""
    if not os.path.exists(NOTES_DIR):
        os.makedirs(NOTES_DIR)

def get_all_notes():
    """Returns a list of all note filenames."""
    ensure_notes_dir()
    return [f for f in os.listdir(NOTES_DIR) if f.endswith(".txt")]

def read_note(filename):
    """Reads the content of a single note."""
    with open(os.path.join(NOTES_DIR, filename), "r") as f:
        return f.read()

def save_note(filename, content):
    """Saves content to a note file."""
    # Basic sanitization to prevent invalid filenames
    filename = "".join(c for c in filename if c.isalnum() or c in (' ', '_', '-')).rstrip()
    if not filename.endswith(".txt"):
        filename += ".txt"
        
    with open(os.path.join(NOTES_DIR, filename), "w") as f:
        f.write(content)
    return filename # Return sanitized filename

def delete_note(filename):
    """Deletes a note file."""
    os.remove(os.path.join(NOTES_DIR, filename))

def run_notes_app():
    """Main function to run the Notes page."""
    st.title("📝 Notes App")
    st.write("Jot down your ideas, reminders, and quick drafts.")

    # Initialize session state for view management
    if 'note_view' not in st.session_state:
        st.session_state.note_view = 'all_notes'
    if 'selected_note' not in st.session_state:
        st.session_state.selected_note = None

    # --- VIEW CONTROLLER ---
    if st.session_state.note_view == 'all_notes':
        display_all_notes()
    elif st.session_state.note_view == 'edit_note':
        display_note_editor()

def display_all_notes():
    """Displays the grid of all notes and the 'Create New' button."""
    if st.button("➕ Create New Note"):
        st.session_state.selected_note = None
        st.session_state.note_view = 'edit_note'
        st.rerun()

    st.markdown("---")
    st.header("Your Notes")

    all_notes = get_all_notes()

    if not all_notes:
        st.info("You don't have any notes yet. Click 'Create New Note' to start.")
        return

    # --- TILED NOTE DISPLAY ---
    cols = st.columns(3)
    for i, note_file in enumerate(all_notes):
        with cols[i % 3]:
            with st.container(border=True):
                note_content = read_note(note_file)
                title = note_file.replace(".txt", "")
                first_line = note_content.split('\n')[0]

                st.subheader(title)
                st.write(f"{first_line}...")
                
                if st.button("Open Note", key=f"open_{note_file}"):
                    st.session_state.selected_note = note_file
                    st.session_state.note_view = 'edit_note'
                    st.rerun()

def display_note_editor():
    """Displays the editor for a new or existing note."""
    is_new_note = st.session_state.selected_note is None
    
    if is_new_note:
        st.header("Create a New Note")
        title = st.text_input("Note Title")
        content = st.text_area("Note Content", height=300)
    else:
        st.header(f"Edit Note: {st.session_state.selected_note.replace('.txt', '')}")
        title = st.session_state.selected_note.replace('.txt', '') # Title is filename, not editable here
        content = st.text_area("Note Content", value=read_note(st.session_state.selected_note), height=300)

    # --- ACTION BUTTONS ---
    col1, col2, col3 = st.columns([1,1,5])

    with col1:
        if st.button("💾 Save"):
            if not title:
                st.error("Title cannot be empty.")
            else:
                save_note(title, content)
                st.success(f"Note '{title}' saved!")
                st.session_state.note_view = 'all_notes'
                st.rerun()

    if not is_new_note:
        with col2:
            if st.button("🗑️ Delete", type="primary"):
                delete_note(st.session_state.selected_note)
                st.success(f"Note '{st.session_state.selected_note}' deleted.")
                st.session_state.note_view = 'all_notes'
                st.rerun()

    st.markdown("---")
    if st.button("⬅️ Back to All Notes"):
        st.session_state.note_view = 'all_notes'
        st.rerun()

