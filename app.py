import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import numpy as np

# Set page config
st.set_page_config(page_title="Sun Brewing Financial Analysis", layout="wide")

st.title("Sun Brewing (A) - Financial Analysis Dashboard")
st.markdown("### Decision Analysis Tool for the Panigoro Family")

# Sidebar for inputs
st.sidebar.header("Input Parameters")

# Market Assumptions
st.sidebar.subheader("Market Assumptions")
current_stock_price = st.sidebar.number_input("Current Stock Price ($)", value=3.00, min_value=1.00, max_value=20.00, step=0.25)
shares_outstanding = st.sidebar.number_input("Shares Outstanding (M)", value=30.0, min_value=20.0, max_value=40.0, step=1.0)
debt = st.sidebar.number_input("Total Debt ($M)", value=216.0, min_value=100.0, max_value=300.0, step=10.0)
family_ownership = st.sidebar.slider("Family Ownership %", min_value=20, max_value=50, value=37)

# Valuation Assumptions
st.sidebar.subheader("Valuation Assumptions")
ebitda_2003 = st.sidebar.number_input("2003E EBITDA ($M)", value=91.4, min_value=50.0, max_value=150.0, step=5.0)
ev_ebitda_multiple = st.sidebar.slider("EV/EBITDA Multiple", min_value=5, max_value=12, value=8)

# Investment Parameters
st.sidebar.subheader("Investment Parameters")
debt_payment = st.sidebar.number_input("Immediate Debt Payment ($M)", value=40.0, min_value=20.0, max_value=60.0)
working_capital = st.sidebar.number_input("Working Capital Needs ($M)", value=30.0, min_value=10.0, max_value=50.0)
capex = st.sidebar.number_input("Capital Expenditure ($M)", value=70.0, min_value=30.0, max_value=100.0)
success_probability = st.sidebar.slider("Success Probability %", min_value=30, max_value=80, value=60)

# Create three columns for exhibits
col1, col2, col3 = st.columns(3)

# Exhibit A: Valuation Analysis
with col1:
    st.subheader("📊 Exhibit A: Valuation Analysis")
    
    # Current Market Valuation
    market_cap = current_stock_price * shares_outstanding
    enterprise_value_current = market_cap + debt
    
    # Intrinsic Valuation
    enterprise_value_intrinsic = ebitda_2003 * ev_ebitda_multiple
    equity_value_intrinsic = enterprise_value_intrinsic - debt
    per_share_intrinsic = equity_value_intrinsic / shares_outstanding
    family_stake_value = equity_value_intrinsic * (family_ownership / 100)
    
    valuation_data = {
        "Metric": ["Stock Price", "Market Cap", "Enterprise Value", "Intrinsic EV", 
                   "Intrinsic Equity Value", "Intrinsic Per Share", "Family Stake Value"],
        "Current": [f"${current_stock_price:.2f}", f"${market_cap:.0f}M", f"${enterprise_value_current:.0f}M",
                   "-", "-", "-", f"${market_cap * family_ownership/100:.0f}M"],
        "Intrinsic": ["-", "-", "-", f"${enterprise_value_intrinsic:.0f}M", 
                     f"${equity_value_intrinsic:.0f}M", f"${per_share_intrinsic:.2f}",
                     f"${family_stake_value:.0f}M"]
    }
    
    df_valuation = pd.DataFrame(valuation_data)
    st.dataframe(df_valuation, width='stretch', hide_index=True)
    
    # Valuation Gap Chart
    fig_val = go.Figure(data=[
        go.Bar(name='Current', x=['Market Cap'], y=[market_cap], marker_color='red'),
        go.Bar(name='Intrinsic', x=['Market Cap'], y=[equity_value_intrinsic], marker_color='green')
    ])
    fig_val.update_layout(height=250, title="Valuation Gap", showlegend=True)
    st.plotly_chart(fig_val, width='stretch')

# Exhibit B: Investment Requirements & Returns
with col2:
    st.subheader("💰 Exhibit B: Investment Analysis")
    
    total_investment = debt_payment + working_capital + capex
    
    # Scenario Analysis
    strategic_partner_value = market_cap * (family_ownership/100) * 1.2  # 20% premium
    family_investment_success = family_stake_value
    family_investment_expected = (success_probability/100) * family_stake_value
    exit_value = market_cap * (family_ownership/100)
    
    scenarios_data = {
        "Scenario": ["Strategic Partner Now", "Family Investment (Success)", 
                    "Family Investment (Expected)", "Exit Now"],
        "Investment": [0, total_investment, total_investment, 0],
        "3-Year Value": [strategic_partner_value, family_investment_success, 
                        family_investment_expected, exit_value],
        "Return": ["N/A", f"{family_investment_success/total_investment:.1f}x", 
                  f"{family_investment_expected/total_investment:.1f}x", "N/A"]
    }
    
    df_scenarios = pd.DataFrame(scenarios_data)
    st.dataframe(df_scenarios, width='stretch', hide_index=True)
    
    # Expected Value Chart
    fig_ev = go.Figure(data=[
        go.Bar(x=['Strategic Partner', 'Family Investment', 'Exit Now'],
               y=[strategic_partner_value, family_investment_expected, exit_value],
               marker_color=['blue', 'green', 'red'])
    ])
    fig_ev.update_layout(height=250, title="Expected Value Comparison ($M)")
    st.plotly_chart(fig_ev, width='stretch')

# Exhibit C: Decision Tree
with col3:
    st.subheader("🎯 Exhibit C: Decision Tree")
    
    # Calculate expected values
    ev_partner = strategic_partner_value
    ev_investment = (success_probability/100) * family_investment_success
    ev_exit = exit_value
    
    decision_data = {
        "Decision": ["Strategic Partner", "Family Investment", "Exit"],
        "Probability": ["100%", f"{success_probability}% success", "100%"],
        "Expected Value ($M)": [ev_partner, ev_investment, ev_exit]
    }
    
    df_decision = pd.DataFrame(decision_data)
    st.dataframe(df_decision, width='stretch', hide_index=True)
    
    # Recommendation
    best_option = max([(ev_partner, "Strategic Partner"), 
                      (ev_investment, "Family Investment"), 
                      (ev_exit, "Exit")], key=lambda x: x[0])
    
    st.info(f"**Recommended Decision:** {best_option[1]}")
    st.metric("Expected Value", f"${best_option[0]:.0f}M")
    
    # Risk-Return Visualization
    fig_risk = go.Figure()
    fig_risk.add_trace(go.Scatter(
        x=[0, success_probability, 100],  # Risk (certainty)
        y=[exit_value, ev_investment, ev_partner],  # Return
        mode='markers+text',
        text=['Exit', 'Family Invest', 'Partner'],
        textposition="top center",
        marker=dict(size=15, color=['red', 'green', 'blue'])
    ))
    fig_risk.update_layout(height=250, title="Risk-Return Profile",
                          xaxis_title="Certainty %", yaxis_title="Value ($M)")
    st.plotly_chart(fig_risk, width='stretch')

# Bottom section - Summary
st.markdown("---")
st.subheader("📋 Executive Summary")

col4, col5 = st.columns(2)

with col4:
    st.metric("Current Undervaluation", 
              f"{(1 - market_cap/equity_value_intrinsic)*100:.1f}%",
              delta=f"Trading at {market_cap/equity_value_intrinsic*100:.0f}% of NAV")
    st.metric("Total Investment Required", f"${total_investment:.0f}M")

with col5:
    st.metric("Breakeven Stock Price", 
              f"${total_investment/family_ownership*100/shares_outstanding:.2f}")
    st.metric("Upside Potential", 
              f"{(family_investment_success-total_investment)/total_investment*100:.0f}%")

# Additional Analysis
st.markdown("---")
st.subheader("🔍 Sensitivity Analysis")

# Create sensitivity table
sensitivities = []
for ebitda_mult in range(6, 11):
    for prob in range(40, 81, 10):
        ev_intrinsic = ebitda_2003 * ebitda_mult - debt
        family_value = ev_intrinsic * (family_ownership/100)
        expected = (prob/100) * family_value
        sensitivities.append({
            'EBITDA Multiple': ebitda_mult,
            'Success Probability': f"{prob}%",
            'Expected Value': f"${expected:.0f}M"
        })

df_sensitivity = pd.DataFrame(sensitivities)
pivot = df_sensitivity.pivot(index='EBITDA Multiple', 
                             columns='Success Probability', 
                             values='Expected Value')

st.dataframe(pivot, width='stretch')

# Footer
st.markdown("---")
st.caption("This analysis tool supports the Sun Brewing (A) case study decision-making process")