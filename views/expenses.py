import streamlit as st
import pandas as pd
import os
from datetime import datetime
import plotly.express as px
import json

# --- FILE PATHS ---
EXPENSES_FILE = "data/expenses/expenses.csv"
BUDGET_FILE = "data/expenses/monthly_budgets.json"

# --- HELPER FUNCTIONS ---

def load_data(file_path, file_type):
    """Generic function to load data from CSV or JSON."""
    if not os.path.exists(file_path):
        if file_type == 'csv':
            return pd.DataFrame(columns=["Date", "Category", "Amount", "Description"])
        elif file_type == 'json':
            return {}
    
    if file_type == 'csv':
        try:
            df = pd.read_csv(file_path)
            for col in ["Date", "Category", "Amount", "Description"]:
                if col not in df.columns:
                    df[col] = None
            return df
        except pd.errors.EmptyDataError:
             return pd.DataFrame(columns=["Date", "Category", "Amount", "Description"])

    elif file_type == 'json':
        try:
            with open(file_path, "r") as f:
                return json.load(f)
        except (json.JSONDecodeError, FileNotFoundError):
            return {}

def save_expense(expense_data):
    """Appends a new expense to the CSV file."""
    df = pd.DataFrame([expense_data])
    df.to_csv(EXPENSES_FILE, mode='a', header=not os.path.exists(EXPENSES_FILE), index=False)

def save_all_expenses(df):
    """Overwrites the expenses CSV with the provided DataFrame."""
    df.to_csv(EXPENSES_FILE, index=False)

def save_budget(budget_data):
    """Saves the monthly budget data to the JSON file."""
    with open(BUDGET_FILE, "w") as f:
        json.dump(budget_data, f, indent=4)

def run_expenses_app():
    """Main function to run the Expense Tracker page."""
    st.title("💰 Expense Tracker & Budget Planner")
    st.write("Track expenses, set monthly budgets, and gain control over your finances.")

    tab1, tab2, tab3, tab4 = st.tabs(["📊 Dashboard", "📝 Monthly Budget", "💸 Add Expense", "📈 All Expenses & Analysis"])

    expenses_df = load_data(EXPENSES_FILE, 'csv')
    budgets = load_data(BUDGET_FILE, 'json')
    current_month_str = datetime.now().strftime("%Y-%m")
    current_budget = budgets.get(current_month_str)

    # --- TAB 1: DASHBOARD ---
    with tab1:
        st.header(f"Dashboard for {datetime.now().strftime('%B %Y')}")
        
        if not current_budget:
            st.warning("You haven't set a budget for this month yet. Please go to the '📝 Monthly Budget' tab to set one.")
        else:
            if not expenses_df.empty and 'Date' in expenses_df.columns and not expenses_df['Date'].isnull().all():
                expenses_df['Date'] = pd.to_datetime(expenses_df['Date'])
                monthly_expenses_df = expenses_df[expenses_df['Date'].dt.strftime('%Y-%m') == current_month_str]
                total_spent = monthly_expenses_df['Amount'].sum()
            else:
                monthly_expenses_df = pd.DataFrame(columns=expenses_df.columns)
                total_spent = 0
            
            income = current_budget.get('income', 0)
            fixed_costs = current_budget.get('investment', 0) + current_budget.get('emis', 0)
            remaining_funds = income - fixed_costs - total_spent

            col1, col2, col3 = st.columns(3)
            col1.metric("Total Income", f"${income:,.2f}")
            col2.metric("Total Spent This Month", f"${total_spent:,.2f}", delta_color="inverse")
            col3.metric("Remaining Discretionary Funds", f"${remaining_funds:,.2f}")

            st.markdown("---")
            st.subheader("Budget vs. Actual Spending")

            budget_mapping = { 'Food': 'budget_food', 'Transport': 'budget_transport', 'Shopping': 'budget_shopping', 'Bills': 'budget_bills', 'Entertainment': 'budget_entertainment', 'Other': 'budget_other' }

            for category, budget_key in budget_mapping.items():
                budgeted_amount = current_budget.get(budget_key, 0)
                
                if not monthly_expenses_df.empty:
                    actual_amount = monthly_expenses_df[monthly_expenses_df['Category'] == category]['Amount'].sum()
                else:
                    actual_amount = 0

                if budgeted_amount > 0:
                    percentage_spent = min((actual_amount / budgeted_amount) * 100, 100) if budgeted_amount > 0 else 0
                    st.write(f"**{category}**: Spent ${actual_amount:,.2f} of ${budgeted_amount:,.2f}")
                    
                    progress_bar = st.progress(int(percentage_spent))
                    if percentage_spent >= 100:
                         st.error(f"You have overspent in the {category} category!")
                else:
                    st.write(f"**{category}**: Spent ${actual_amount:,.2f} (No budget set)")
            
            st.markdown("---")
            st.subheader("Smart Savings Suggestion")
            if remaining_funds > 0:
                to_invest = remaining_funds * 0.5; to_save = remaining_funds * 0.5
                st.success(f"You have **${remaining_funds:,.2f}** remaining. Consider allocating:")
                st.markdown(f"- **${to_invest:,.2f}** towards additional investments.")
                st.markdown(f"- **${to_save:,.2f}** to your savings.")
            else:
                st.warning("You have overspent your budget. Review your expenses to get back on track.")

    # --- TAB 2: MONTHLY BUDGET ---
    with tab2:
        st.header(f"Set/Edit Budget for {datetime.now().strftime('%B %Y')}")
        
        with st.form("budget_form"):
            budget_data_for_form = budgets.get(current_month_str, {})
            income = st.number_input("Total Monthly Income", min_value=0.0, value=budget_data_for_form.get("income", 0.0), step=100.0)
            investment = st.number_input("Planned Investments", min_value=0.0, value=budget_data_for_form.get("investment", 0.0), step=50.0)
            emis = st.number_input("Total EMIs/Fixed Payments", min_value=0.0, value=budget_data_for_form.get("emis", 0.0), step=50.0)
            st.markdown("---")
            st.markdown("**Budget for Variable Expenses**")
            budget_food = st.number_input("Food (Groceries & Restaurants)", min_value=0.0, value=budget_data_for_form.get("budget_food", 0.0), step=20.0)
            budget_transport = st.number_input("Transport", min_value=0.0, value=budget_data_for_form.get("budget_transport", 0.0), step=20.0)
            budget_shopping = st.number_input("Shopping", min_value=0.0, value=budget_data_for_form.get("budget_shopping", 0.0), step=20.0)
            budget_bills = st.number_input("Bills (Utilities, etc.)", min_value=0.0, value=budget_data_for_form.get("budget_bills", 0.0), step=20.0)
            budget_entertainment = st.number_input("Entertainment", min_value=0.0, value=budget_data_for_form.get("budget_entertainment", 0.0), step=20.0)
            budget_other = st.number_input("Other", min_value=0.0, value=budget_data_for_form.get("budget_other", 0.0), step=20.0)
            
            if st.form_submit_button("Save Budget"):
                budgets[current_month_str] = { "income": income, "investment": investment, "emis": emis, "budget_food": budget_food, "budget_transport": budget_transport, "budget_shopping": budget_shopping, "budget_bills": budget_bills, "budget_entertainment": budget_entertainment, "budget_other": budget_other }
                save_budget(budgets); st.success("Budget for this month saved!"); st.rerun()
    
    # --- TAB 3: ADD EXPENSE ---
    with tab3:
        st.header("Add a New Expense")
        if not current_budget:
            st.warning("Please set a budget for the current month in the '📝 Monthly Budget' tab before adding expenses.")
        else:
            # --- NEW: Show remaining balance ---
            if not expenses_df.empty and 'Date' in expenses_df.columns and not expenses_df['Date'].isnull().all():
                expenses_df['Date'] = pd.to_datetime(expenses_df['Date'])
                monthly_expenses_df = expenses_df[expenses_df['Date'].dt.strftime('%Y-%m') == current_month_str]
                total_spent = monthly_expenses_df['Amount'].sum()
            else: total_spent = 0
            
            income = current_budget.get('income', 0)
            fixed_costs = current_budget.get('investment', 0) + current_budget.get('emis', 0)
            remaining_funds = income - fixed_costs - total_spent
            st.info(f"Remaining Discretionary Funds: ${remaining_funds:,.2f}")
            # --- END NEW ---

            with st.form("new_expense_form", clear_on_submit=True):
                date = st.date_input("Date", value=datetime.today())
                category = st.selectbox("Category", ["Food", "Transport", "Shopping", "Bills", "Entertainment", "Other"])
                amount = st.number_input("Amount", min_value=0.01, step=0.01, format="%.2f")
                description = st.text_input("Description (Optional)")
                
                if st.form_submit_button("Add Expense"):
                    allow_save = True
                    if amount > remaining_funds:
                        allow_save = False
                        st.error(f"This expense exceeds your remaining funds of ${remaining_funds:,.2f}. Cannot add transaction.")

                    if allow_save:
                        new_expense = { "Date": date.strftime("%Y-%m-%d"), "Category": category, "Amount": amount, "Description": description }
                        save_expense(new_expense); st.success("Expense added successfully!"); st.rerun()

    # --- TAB 4: ALL EXPENSES & ANALYSIS ---
    with tab4:
        st.header("All Expenses & Analysis")
        if expenses_df.empty or expenses_df['Date'].isnull().all():
            st.info("You have no expenses recorded yet. Add one from the 'Add Expense' tab.")
        else:
            expenses_df_display = expenses_df.sort_values(by="Date", ascending=False).copy()
            st.dataframe(expenses_df_display, use_container_width=True)
            
            st.markdown("---")
            st.subheader("Delete an Expense")
            if not expenses_df_display.empty:
                # --- NEW: Delete functionality ---
                delete_index = st.selectbox("Select expense to delete (by index)", expenses_df_display.index)
                if st.button("🗑️ Delete Selected Expense", type="primary"):
                    expenses_df = expenses_df.drop(index=delete_index).reset_index(drop=True)
                    save_all_expenses(expenses_df)
                    st.success(f"Expense at index {delete_index} has been deleted.")
                    st.rerun()
                # --- END NEW ---

            st.markdown("---")
            st.subheader("Spending by Category")
            fig_pie = px.pie( expenses_df, values="Amount", names="Category", title="Overall Expense Distribution", hole=0.3 )
            st.plotly_chart(fig_pie, use_container_width=True)

