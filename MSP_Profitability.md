MSP Profitability Analyzer
📌 Overview

This project helps Managed Service Providers (MSPs) quickly evaluate client profitability by analyzing costs and revenue inputs.
It calculates profit margins, classifies clients as Profit / Borderline / Loss, and uses Gemini CLI (Agent Mode) to generate actionable CFO-style recommendations.

⚙️ Features

Take client inputs:

client_name

infra_cost

tech_support_hours

cloud_bills

revenue

Compute true profit margin.

Categorize clients into:

✅ Profit (margin > 15%)

⚠️ Borderline (5–15%)

❌ Loss (margin < 5%)

Save results in structured JSON under results/Result_$ClientName.json.

Recommendations are AI-generated using Gemini CLI (not hardcoded).

🏗️ Project Structure
MSP_profitability.py       # Main script
results/                   # Folder where JSON outputs are saved
README.md                  # Project documentation

📤 Output Example

Each client run generates a JSON file like:

{
  "client": "Dominos",
  "infra_cost": 50000,
  "tech_support_hours": 120,
  "cloud_bills": 70000,
  "revenue": 180000,
  "profit_margin": 22.2,
  "status": "Profit",
  "recommendation": "Double down on this profitable client with upsell opportunities."
}

🚀 How It Works

Run MSP_profitability.py.

Enter client details (costs, revenue, etc.).

Script calculates profitability.

Gemini CLI is invoked to generate tailored recommendations.

JSON report is saved under results/.

🔑 Requirements

Python 3.8+

Gemini CLI
 (Agent Mode access required)

✅ Instructions for Developers

Do not hardcode recommendations. Always fetch from Gemini CLI.

Keep code modular and well-documented.

Store secrets/keys securely (never commit to repo).

Use only standard Python libraries (json, os) and Gemini CLI.