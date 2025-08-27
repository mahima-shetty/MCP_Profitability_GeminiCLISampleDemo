import json
import os
import subprocess
import argparse

def get_client_inputs():
    """Gets client inputs from the command line."""
    parser = argparse.ArgumentParser(description='MSP Profitability Analyzer')
    parser.add_argument('--client-name', required=True, help='Client name')
    parser.add_argument('--infra-cost', type=float, required=True, help='Infrastructure cost')
    parser.add_argument('--tech-support-hours', type=float, required=True, help='Tech support hours')
    parser.add_argument('--cloud-bills', type=float, required=True, help='Cloud bills')
    parser.add_argument('--revenue', type=float, required=True, help='Revenue')
    args = parser.parse_args()
    return args.client_name, args.infra_cost, args.tech_support_hours, args.cloud_bills, args.revenue

def calculate_profit_margin(infra_cost, tech_support_hours, cloud_bills, revenue):
    """Calculates the profit margin."""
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
            print(f"Error calling Gemini CLI: {stderr}")
            return "Could not generate a recommendation at this time."
        return stdout.strip()
    except (subprocess.CalledProcessError, FileNotFoundError) as e:
        print(f"Error calling Gemini CLI: {e}")
        return "Could not generate a recommendation at this time."

def main():
    """Main function to run the profitability analyzer."""
    
    # Get the absolute path of the script's directory
    script_dir = os.path.dirname(os.path.abspath(__file__))
    results_dir = os.path.join(script_dir, "results")

    client_name, infra_cost, tech_support_hours, cloud_bills, revenue = get_client_inputs()
    profit_margin = calculate_profit_margin(infra_cost, tech_support_hours, cloud_bills, revenue)
    status = categorize_client(profit_margin)
    
    recommendation = get_recommendation(client_name, infra_cost, tech_support_hours, cloud_bills, revenue, profit_margin, status)
    
    save_results(client_name, infra_cost, tech_support_hours, cloud_bills, revenue, profit_margin, status, recommendation, results_dir)
    
    print(f"\nProfitability analysis for {client_name} completed. Results saved to {results_dir}/Result_{client_name}.json")


if __name__ == "__main__":
    main()