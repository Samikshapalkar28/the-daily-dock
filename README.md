# 📌 The Daily Dock

A comprehensive personal productivity dashboard built with Python and Streamlit to help you manage tasks, track expenses, take notes, and reflect on your daily progress.

## 📋 Project Overview

The Daily Dock is an all-in-one personal management application that combines multiple productivity tools into a single, easy-to-use interface. Switch seamlessly between different tools using intuitive sidebar navigation and keep all your personal data organized in one place.

## ✨ Features

### ✅ To-Do List
- Create and manage tasks with descriptions
- Set due dates and priority levels (Low, Medium, High, Urgent)
- Mark tasks as completed with visual indicators
- Filter tasks by status and priority
- Color-coded priorities and overdue task highlighting
- Automatic sorting (pending tasks first, then by due date)

### 📝 Notes App
- Create and edit text-based notes
- Grid-based note display for easy browsing
- Quick preview of note content
- Simple file-based storage system
- Delete unwanted notes

### 💰 Expense Tracker & Budget Planner
- **Dashboard**: View monthly spending summary and remaining funds
- **Monthly Budget**: Set income, investments, EMIs, and category-wise budgets
- **Add Expense**: Record expenses with date, category, amount, and description
- **Analysis**: View all expenses and spending distribution by category
- Real-time budget vs. actual spending comparison
- Progress bars for each expense category
- Smart savings suggestions based on remaining funds
- Overspending alerts and prevention
- Delete expense functionality

### 📖 Personal Journal
- Daily journal entries with mood tracking
- Record daily goals and learnings
- View and review past journal entries
- Mood slider with emoji indicators
- Date-based entry organization

## 🛠️ Technology Stack

- **Python**: Core programming language
- **Streamlit**: Web application framework and UI
- **Pandas**: Data manipulation and CSV handling
- **Plotly Express**: Interactive data visualizations
- **streamlit-option-menu**: Enhanced sidebar navigation
- **JSON**: Data storage for structured information

## 📂 File Structure

```
the-daily-dock/
├── app.py                      # Main application entry point
├── views/
│   ├── todo.py                 # To-Do List functionality
│   ├── notes.py                # Notes App functionality
│   ├── expenses.py             # Expense Tracker functionality
│   └── journal.py              # Journal functionality
├── data/                       # User data storage (auto-created)
│   ├── todo/
│   │   └── todos.json          # Task data
│   ├── notes/
│   │   └── *.txt               # Individual note files
│   ├── expenses/
│   │   ├── expenses.csv        # Expense records
│   │   └── monthly_budgets.json # Budget data
│   └── journal/
│       └── journal.json        # Journal entries
├── requirements.txt            # Python dependencies
└── README.md                   # Project documentation
```

## 🚀 Getting Started

### Prerequisites

- Python 3.7 or higher
- pip (Python package installer)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd the-daily-dock
```

2. Install the required dependencies:
```bash
pip install -r requirements.txt
```

### Usage

Run the Streamlit application:
```bash
streamlit run app.py
```

The application will automatically open in your default web browser at `http://localhost:8501`

## 💡 How It Works

1. **Data Storage**: All user data is stored locally in the `data/` directory
   - To-Do items and journal entries use JSON format
   - Notes are stored as individual text files
   - Expenses use CSV format with JSON for budget configuration

2. **Navigation**: Use the sidebar menu to switch between different productivity tools

3. **Auto-Save**: Changes are automatically saved when you:
   - Add or complete tasks
   - Create or edit notes
   - Add expenses or set budgets
   - Save journal entries

4. **Budget Tracking**: The expense tracker intelligently:
   - Calculates remaining discretionary funds
   - Prevents overspending with validation
   - Provides category-wise budget tracking
   - Suggests savings allocations

## 🎨 Customization

- **Default Page**: Change `default_index` in `app.py` to set which tool opens by default
- **Layout**: Modify `layout` parameter in page config for different display options
- **Categories**: Add or modify expense categories in `expenses.py`
- **Priority Levels**: Customize task priority options in `todo.py`

## 🔮 Future Enhancements

- Data export functionality (CSV, PDF reports)
- Cloud synchronization for multi-device access
- Advanced analytics and trend visualization
- Recurring tasks and expense automation
- Dark/light theme toggle
- Mobile-responsive design improvements
- Data backup and restore features
- Calendar view for tasks and expenses

## 📄 License

This project is open source and available for personal use and modification.

## 🙏 Acknowledgments

Built with Streamlit and Python to demonstrate a practical, beginner-friendly approach to building productivity applications.