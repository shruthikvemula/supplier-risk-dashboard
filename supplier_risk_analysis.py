"""
Supplier Risk Dashboard - Multi-Metric Risk Visualization & Analytics
Comprehensive supplier risk scoring and procurement insights
Author: Shruthik Vemula
"""

import pandas as pd
import numpy as np
from datetime import datetime, timedelta
import warnings
warnings.filterwarnings('ignore')

print("=" * 90)
print("SUPPLIER RISK DASHBOARD - RISK VISUALIZATION & ANALYTICS")
print("=" * 90)

# ============================================================================
# PART 1: SUPPLIER DATA GENERATION
# ============================================================================

print("\n[1/4] Generating supplier performance data...")

np.random.seed(42)

# Define suppliers (Real-looking names)
suppliers = [
    'GlobalTech Logistics', 'Apex Manufacturing', 'Premier Components Inc',
    'Efficient Supply Co', 'Quality First Industries', 'Northeast Distributors',
    'Strategic Partners LLC', 'Premium Materials', 'Reliable Enterprises',
    'Direct Supply Solutions', 'Elite Production Group', 'Hub Distribution',
    'Union Trading Company', 'Integrated Services', 'Advanced Sourcing'
]

supplier_data = []

for supplier in suppliers:
    # Delivery reliability metrics (0-100%)
    on_time_delivery = np.random.uniform(75, 99)
    
    # Cost variance (% deviation from contract)
    cost_variance = np.random.uniform(-5, 15)  # Can be -5% to +15%
    
    # Quality metrics
    defect_rate = np.random.uniform(0, 8)  # % of defective units
    
    # Order fill rate (0-100%)
    order_fill_rate = np.random.uniform(80, 100)
    
    # Lead time (days)
    lead_time = np.random.uniform(5, 60)
    
    # Sustainability score (0-100)
    sustainability_score = np.random.uniform(20, 100)
    
    # Financial stability (0-100)
    financial_stability = np.random.uniform(40, 100)
    
    # Communication score (0-100)
    communication_score = np.random.uniform(60, 100)
    
    # Number of orders in last 12 months
    num_orders = np.random.randint(10, 150)
    
    # Annual spend ($)
    annual_spend = np.random.uniform(50000, 5000000)
    
    # Recent incidents (0-5)
    recent_incidents = np.random.poisson(1)
    
    supplier_data.append({
        'Supplier_ID': f'SUP_{len(supplier_data)+1:03d}',
        'Supplier_Name': supplier,
        'On_Time_Delivery_%': round(on_time_delivery, 1),
        'Cost_Variance_%': round(cost_variance, 1),
        'Defect_Rate_%': round(defect_rate, 1),
        'Order_Fill_Rate_%': round(order_fill_rate, 1),
        'Lead_Time_Days': int(lead_time),
        'Sustainability_Score': int(sustainability_score),
        'Financial_Stability_Score': int(financial_stability),
        'Communication_Score': int(communication_score),
        'Orders_12M': num_orders,
        'Annual_Spend_$': int(annual_spend),
        'Recent_Incidents': recent_incidents,
        'Last_Assessment_Date': (datetime.now() - timedelta(days=np.random.randint(1, 90))).strftime('%Y-%m-%d')
    })

df_suppliers = pd.DataFrame(supplier_data)

print(f"   ✓ Generated data for {len(df_suppliers)} suppliers")
print(f"   ✓ Metrics tracked: 13 key performance indicators")
print(f"   ✓ Total annual spend across all suppliers: ${df_suppliers['Annual_Spend_$'].sum():,.0f}")

# ============================================================================
# PART 2: RISK SCORING CALCULATION
# ============================================================================

print("\n[2/4] Calculating multi-dimensional risk scores...")

# Normalize metrics to 0-100 scale (higher = riskier)
df_suppliers['Delivery_Risk'] = 100 - df_suppliers['On_Time_Delivery_%']
df_suppliers['Cost_Risk'] = df_suppliers['Cost_Variance_%'] * 2  # Amplify cost variance impact
df_suppliers['Quality_Risk'] = df_suppliers['Defect_Rate_%'] * 5  # Amplify defect impact
df_suppliers['Fill_Rate_Risk'] = 100 - df_suppliers['Order_Fill_Rate_%']
df_suppliers['Lead_Time_Risk'] = (df_suppliers['Lead_Time_Days'] / 60) * 100  # Normalize to 0-100
df_suppliers['Sustainability_Risk'] = 100 - df_suppliers['Sustainability_Score']
df_suppliers['Financial_Risk'] = 100 - df_suppliers['Financial_Stability_Score']
df_suppliers['Communication_Risk'] = 100 - df_suppliers['Communication_Score']
df_suppliers['Incident_Risk'] = df_suppliers['Recent_Incidents'] * 10  # Each incident = 10 risk points

# Cap at 100
risk_columns = [col for col in df_suppliers.columns if 'Risk' in col]
for col in risk_columns:
    df_suppliers[col] = df_suppliers[col].clip(0, 100)

# Calculate Overall Risk Score (weighted average)
weights = {
    'Delivery_Risk': 0.20,
    'Quality_Risk': 0.25,
    'Cost_Risk': 0.15,
    'Financial_Risk': 0.20,
    'Sustainability_Risk': 0.10,
    'Fill_Rate_Risk': 0.05,
    'Communication_Risk': 0.05
}

df_suppliers['Overall_Risk_Score'] = (
    df_suppliers['Delivery_Risk'] * weights['Delivery_Risk'] +
    df_suppliers['Quality_Risk'] * weights['Quality_Risk'] +
    df_suppliers['Cost_Risk'] * weights['Cost_Risk'] +
    df_suppliers['Financial_Risk'] * weights['Financial_Risk'] +
    df_suppliers['Sustainability_Risk'] * weights['Sustainability_Risk'] +
    df_suppliers['Fill_Rate_Risk'] * weights['Fill_Rate_Risk'] +
    df_suppliers['Communication_Risk'] * weights['Communication_Risk']
)

df_suppliers['Overall_Risk_Score'] = df_suppliers['Overall_Risk_Score'].round(2)

# Classify risk level
def classify_risk(score):
    if score < 25:
        return 'Low Risk'
    elif score < 50:
        return 'Medium Risk'
    elif score < 75:
        return 'High Risk'
    else:
        return 'Critical Risk'

df_suppliers['Risk_Category'] = df_suppliers['Overall_Risk_Score'].apply(classify_risk)

print(f"   ✓ Risk scoring methodology: Weighted average of 7 key metrics")
print(f"   ✓ Weight distribution:")
for metric, weight in weights.items():
    print(f"      - {metric}: {weight*100:.0f}%")

# ============================================================================
# PART 3: RISK ANALYSIS
# ============================================================================

print("\n[3/4] Analyzing supplier risk profile...")

# Risk distribution
risk_dist = df_suppliers['Risk_Category'].value_counts()
print(f"\n   Risk Distribution Across {len(df_suppliers)} Suppliers:")
for category in ['Low Risk', 'Medium Risk', 'High Risk', 'Critical Risk']:
    if category in risk_dist.index:
        count = risk_dist[category]
        pct = (count / len(df_suppliers)) * 100
        print(f"   - {category}: {count} suppliers ({pct:.1f}%)")
    else:
        print(f"   - {category}: 0 suppliers (0.0%)")

# Top at-risk suppliers
print(f"\n   Top 5 At-Risk Suppliers (Highest Risk Scores):")
top_risk = df_suppliers.nlargest(5, 'Overall_Risk_Score')[['Supplier_Name', 'Overall_Risk_Score', 'Risk_Category']]
for idx, row in top_risk.iterrows():
    print(f"   {idx+1}. {row['Supplier_Name']}: {row['Overall_Risk_Score']:.1f} ({row['Risk_Category']})")

# Most reliable suppliers
print(f"\n   Top 5 Most Reliable Suppliers (Lowest Risk Scores):")
best = df_suppliers.nsmallest(5, 'Overall_Risk_Score')[['Supplier_Name', 'Overall_Risk_Score', 'Risk_Category']]
for idx, row in best.iterrows():
    print(f"   {idx+1}. {row['Supplier_Name']}: {row['Overall_Risk_Score']:.1f} ({row['Risk_Category']})")

# Spend concentration
print(f"\n   Spend Analysis:")
top_spend = df_suppliers.nlargest(5, 'Annual_Spend_$')[['Supplier_Name', 'Annual_Spend_$', 'Overall_Risk_Score']]
total_spend = df_suppliers['Annual_Spend_$'].sum()
concentration = (top_spend['Annual_Spend_$'].sum() / total_spend) * 100
print(f"   - Total spend across all suppliers: ${total_spend:,.0f}")
print(f"   - Top 5 suppliers account for: {concentration:.1f}% of spend")
print(f"   - Largest supplier: {df_suppliers.loc[df_suppliers['Annual_Spend_$'].idxmax(), 'Supplier_Name']}")
print(f"     (Annual spend: ${df_suppliers['Annual_Spend_$'].max():,.0f})")

# ============================================================================
# PART 4: PROCUREMENT RECOMMENDATIONS
# ============================================================================

print("\n[4/4] Generating procurement recommendations...")

critical_suppliers = df_suppliers[df_suppliers['Risk_Category'] == 'Critical Risk']
high_risk_suppliers = df_suppliers[df_suppliers['Risk_Category'] == 'High Risk']

print(f"\n   Actionable Insights:")
print(f"   ✓ {len(critical_suppliers)} Critical Risk suppliers require immediate attention")
print(f"   ✓ {len(high_risk_suppliers)} High Risk suppliers need monitoring and improvement plans")

if len(critical_suppliers) > 0:
    print(f"\n   Recommended Actions for Critical Risk Suppliers:")
    for idx, supplier in critical_suppliers.iterrows():
        print(f"\n   • {supplier['Supplier_Name']} (Risk Score: {supplier['Overall_Risk_Score']:.1f})")
        
        # Identify specific issues
        issues = []
        if supplier['On_Time_Delivery_%'] < 85:
            issues.append(f"Low on-time delivery ({supplier['On_Time_Delivery_%']:.1f}%)")
        if supplier['Defect_Rate_%'] > 5:
            issues.append(f"High defect rate ({supplier['Defect_Rate_%']:.1f}%)")
        if supplier['Cost_Variance_%'] > 10:
            issues.append(f"High cost variance (+{supplier['Cost_Variance_%']:.1f}%)")
        if supplier['Financial_Stability_Score'] < 60:
            issues.append(f"Financial stability concerns (Score: {supplier['Financial_Stability_Score']})")
        
        if issues:
            for issue in issues:
                print(f"     - {issue}")
        
        print(f"     Action: Develop improvement plan / Consider alternative suppliers")

# ============================================================================
# EXPORT DATA FOR TABLEAU
# ============================================================================

print(f"\n{'='*90}")
print(f"EXPORTING DATA FOR TABLEAU DASHBOARD")
print(f"{'='*90}")

# Select key columns for Tableau
tableau_columns = [
    'Supplier_ID', 'Supplier_Name', 'Overall_Risk_Score', 'Risk_Category',
    'On_Time_Delivery_%', 'Defect_Rate_%', 'Cost_Variance_%', 'Order_Fill_Rate_%',
    'Lead_Time_Days', 'Sustainability_Score', 'Financial_Stability_Score',
    'Communication_Score', 'Orders_12M', 'Annual_Spend_$', 'Recent_Incidents',
    'Last_Assessment_Date',
    'Delivery_Risk', 'Quality_Risk', 'Cost_Risk', 'Financial_Risk',
    'Sustainability_Risk', 'Fill_Rate_Risk', 'Communication_Risk', 'Incident_Risk'
]

df_tableau = df_suppliers[tableau_columns].copy()

# Export to CSV
df_tableau.to_csv('/home/claude/projects/supplier-risk-dashboard/supplier_risk_data.csv', index=False)

print(f"\n✓ Exported {len(df_tableau)} suppliers with {len(tableau_columns)} metrics")
print(f"✓ File: supplier_risk_data.csv")

# Create summary statistics
summary_stats = {
    'Metric': [
        'Total Suppliers',
        'Low Risk Suppliers',
        'Medium Risk Suppliers',
        'High Risk Suppliers',
        'Critical Risk Suppliers',
        'Average Risk Score',
        'Highest Risk Score',
        'Lowest Risk Score',
        'Total Annual Spend',
        'Average Annual Spend per Supplier'
    ],
    'Value': [
        len(df_suppliers),
        len(df_suppliers[df_suppliers['Risk_Category'] == 'Low Risk']),
        len(df_suppliers[df_suppliers['Risk_Category'] == 'Medium Risk']),
        len(df_suppliers[df_suppliers['Risk_Category'] == 'High Risk']),
        len(df_suppliers[df_suppliers['Risk_Category'] == 'Critical Risk']),
        f"{df_suppliers['Overall_Risk_Score'].mean():.2f}",
        f"{df_suppliers['Overall_Risk_Score'].max():.2f}",
        f"{df_suppliers['Overall_Risk_Score'].min():.2f}",
        f"${df_suppliers['Annual_Spend_$'].sum():,.0f}",
        f"${df_suppliers['Annual_Spend_$'].mean():,.0f}"
    ]
}

summary_df = pd.DataFrame(summary_stats)
summary_df.to_csv('/home/claude/projects/supplier-risk-dashboard/risk_summary.csv', index=False)

print(f"✓ File: risk_summary.csv")

print(f"\n{'='*90}")
print(f"SUPPLIER RISK ANALYSIS COMPLETE")
print(f"{'='*90}\n")

# Print final summary
print(f"\nRisk Summary Statistics:")
print(summary_df.to_string(index=False))
