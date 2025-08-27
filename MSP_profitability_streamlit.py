import streamlit as st
import json
import os
import subprocess

def calculate_profit_margin(infra_cost, tech_support_hours, cloud_bills, revenue):
    """Calculates the profit margin."""
    if revenue == 0:
        return 0
    total_cost = infra_cost + (tech_support_hours * 50) + cloud_bills  # Assuming $50/hr for support
    profit = revenue - total_cost
    profit_margin = (profit / revenue) * 100
    return profit_margin

def categorize_client(profit_margin):
    """Categorizes the client based on profit margin."""
    if profit_margin > 15:
        return "Profit"
    elif 5 <= profit_margin <= 15:
        return "Borderline"
    else:
        return "Loss"

def save_results(client_name, infra_cost, tech_support_hours, cloud_bills, revenue, profit_margin, status, recommendation, results_dir):
    """Saves the results to a JSON file."""
    if not os.path.exists(results_dir):
        os.makedirs(results_dir)
    
    result = {
        "client": client_name,
        "infra_cost": infra_cost,
        "tech_support_hours": tech_support_hours,
        "cloud_bills": cloud_bills,
        "revenue": revenue,
        "profit_margin": round(profit_margin, 2),
        "status": status,
        "recommendation": recommendation
    }
    
    file_path = os.path.join(results_dir, f"Result_{client_name}.json")
    with open(file_path, "w") as f:
        json.dump(result, f, indent=2)

def get_recommendation(client_name, infra_cost, tech_support_hours, cloud_bills, revenue, profit_margin, status):
    """Gets a recommendation from the Gemini CLI."""
    prompt = f"""Analyze the following client data and provide a CFO-style recommendation.

Client: {client_name}
Infrastructure Cost: ${infra_cost:,.2f}
Tech Support Hours: {tech_support_hours}
Cloud Bills: ${cloud_bills:,.2f}
Revenue: ${revenue:,.2f}
Profit Margin: {profit_margin:.2f}%

Recommendation:"""

    try:
        command = ['gemini', '-p', prompt]
        process = subprocess.Popen(command, stdin=subprocess.PIPE, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        stdout, stderr = process.communicate(input=prompt)
        if process.returncode != 0:
            st.error(f"Error calling Gemini CLI: {stderr}")
            return "Could not generate a recommendation at this time."
        return stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        st.error(f"Error calling Gemini CLI: {e}")
        return "Could not generate a recommendation at this time."

def main():
    """Main function to run the profitability analyzer streamlit app."""
    
    st.title("MSP Profitability Analyzer")

    # Get the absolute path of the script's directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    results_dir = os.path.join(script_dir, "results")

    st.sidebar.header("Client Details")
    client_name = st.sidebar.text_input("Client Name")
    infra_cost = st.sidebar.number_input("Infrastructure Cost", min_value=0.0, format="%.2f")
    tech_support_hours = st.sidebar.number_input("Tech Support Hours", min_value=0.0, format="%.2f")
    cloud_bills = st.sidebar.number_input("Cloud Bills", min_value=0.0, format="%.2f")
    revenue = st.sidebar.number_input("Revenue", min_value=0.0, format="%.2f")

    if st.sidebar.button("Analyze"):
        if not client_name:
            st.sidebar.error("Client name is required.")
        else:
            profit_margin = calculate_profit_margin(infra_cost, tech_support_hours, cloud_bills, revenue)
            status = categorize_client(profit_margin)
            
            st.header(f"Analysis for {client_name}")
            
            col1, col2 = st.columns(2)
            col1.metric("Profit Margin", f"{profit_margin:.2f}%")
            
            if status == "Profit":
                col2.success(f"Status: {status}")
            elif status == "Borderline":
                col2.warning(f"Status: {status}")
            else:
                col2.error(f"Status: {status}")

            with st.spinner("Generating recommendation..."):
                recommendation = get_recommendation(client_name, infra_cost, tech_support_hours, cloud_bills, revenue, profit_margin, status)
            
            st.subheader("Recommendation")
            st.write(recommendation)
            
            save_results(client_name, infra_cost, tech_support_hours, cloud_bills, revenue, profit_margin, status, recommendation, results_dir)
            st.success(f"Results saved to {results_dir}/Result_{client_name}.json")


if __name__ == "__main__":
    main()
