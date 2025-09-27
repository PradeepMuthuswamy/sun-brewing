import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px
import numpy as np

# Set page config
st.set_page_config(page_title="Sun Brewing (A) - Strategic Decision Analysis", layout="wide")

st.title("Sun Brewing (A) - Strategic Decision Analysis")
st.markdown("### Investment Decision Framework for the Khemka Family")

# Sidebar for inputs
st.sidebar.header("Case Parameters")

# Historical Context
st.sidebar.subheader("Historical Context")
st.sidebar.info("""
**1999 Context:**
- Family stake: 37% (down from 71% pre-GDR)
- Previous GDR raised $42M in 1995
- Stock trading below NAV
- Need for additional capital
""")

# Market Parameters
st.sidebar.subheader("Market Assumptions")
current_stock_price = st.sidebar.number_input("Current Stock Price ($)", value=3.00, min_value=1.00, max_value=10.00, step=0.25)
shares_outstanding = st.sidebar.number_input("Shares Outstanding (M)", value=30.0, min_value=20.0, max_value=50.0, step=1.0)
total_debt = st.sidebar.number_input("Total Debt ($M)", value=216.0, min_value=150.0, max_value=300.0, step=10.0)
family_ownership = st.sidebar.slider("Family Ownership %", min_value=30, max_value=45, value=37)

# Valuation Parameters
st.sidebar.subheader("Valuation Assumptions")
ebitda_2003 = st.sidebar.number_input("2003E EBITDA ($M)", value=91.4, min_value=50.0, max_value=150.0, step=5.0)
ev_ebitda_multiple = st.sidebar.slider("EV/EBITDA Multiple (Industry)", min_value=6, max_value=12, value=8)
nav_per_share = st.sidebar.number_input("Net Asset Value per Share ($)", value=10.00, min_value=5.00, max_value=20.00, step=0.50)

# Investment Requirements
st.sidebar.subheader("Capital Requirements")
immediate_debt_payment = st.sidebar.number_input("Debt Repayment ($M)", value=40.0, min_value=20.0, max_value=80.0, step=5.0)
working_capital_needs = st.sidebar.number_input("Working Capital ($M)", value=30.0, min_value=10.0, max_value=50.0, step=5.0)
capacity_expansion = st.sidebar.number_input("Capacity Expansion ($M)", value=70.0, min_value=30.0, max_value=120.0, step=10.0)
turnaround_probability = st.sidebar.slider("Turnaround Success Probability %", min_value=40, max_value=80, value=60)

# Strategic Partner Terms
st.sidebar.subheader("Strategic Partner Terms")
partner_premium = st.sidebar.slider("Partner Acquisition Premium %", min_value=10, max_value=40, value=20)
partner_synergies = st.sidebar.slider("Expected Synergies Value ($M)", min_value=0, max_value=100, value=50, step=10)

# Create main analysis sections
tab1, tab2, tab3, tab4 = st.tabs(["📊 Valuation Analysis", "🎯 Strategic Options", "💰 Decision Tree", "📈 Sensitivity Analysis"])

with tab1:
    st.header("Valuation Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Current Market Position")
        
        # Current valuations
        market_cap = current_stock_price * shares_outstanding
        enterprise_value_current = market_cap + total_debt
        family_stake_market = market_cap * (family_ownership / 100)
        discount_to_nav = ((current_stock_price / nav_per_share) - 1) * 100
        
        # Display metrics
        st.metric("Current Stock Price", f"${current_stock_price:.2f}")
        st.metric("Market Capitalization", f"${market_cap:.0f}M")
        st.metric("Enterprise Value", f"${enterprise_value_current:.0f}M")
        st.metric("Family Stake Value (Market)", f"${family_stake_market:.0f}M")
        st.metric("Trading vs NAV", f"{discount_to_nav:.1f}%", 
                 delta="Discount" if discount_to_nav < 0 else "Premium")
        
    with col2:
        st.subheader("Intrinsic Valuation")
        
        # Intrinsic valuations
        enterprise_value_intrinsic = ebitda_2003 * ev_ebitda_multiple
        equity_value_intrinsic = enterprise_value_intrinsic - total_debt
        intrinsic_per_share = equity_value_intrinsic / shares_outstanding
        family_stake_intrinsic = equity_value_intrinsic * (family_ownership / 100)
        upside_potential = ((intrinsic_per_share / current_stock_price) - 1) * 100
        
        # Display metrics
        st.metric("Intrinsic Enterprise Value", f"${enterprise_value_intrinsic:.0f}M")
        st.metric("Intrinsic Equity Value", f"${equity_value_intrinsic:.0f}M")
        st.metric("Intrinsic Price per Share", f"${intrinsic_per_share:.2f}")
        st.metric("Family Stake Value (Intrinsic)", f"${family_stake_intrinsic:.0f}M")
        st.metric("Upside Potential", f"{upside_potential:.1f}%")
    
    # Valuation comparison chart
    st.subheader("Valuation Comparison")
    fig_val = go.Figure()
    
    fig_val.add_trace(go.Bar(
        name='Current Market',
        x=['Stock Price', 'Family Stake Value'],
        y=[current_stock_price, family_stake_market],
        marker_color='lightcoral',
        text=[f'${current_stock_price:.2f}', f'${family_stake_market:.0f}M'],
        textposition='outside'
    ))
    
    fig_val.add_trace(go.Bar(
        name='Intrinsic Value',
        x=['Stock Price', 'Family Stake Value'],
        y=[intrinsic_per_share, family_stake_intrinsic],
        marker_color='lightgreen',
        text=[f'${intrinsic_per_share:.2f}', f'${family_stake_intrinsic:.0f}M'],
        textposition='outside'
    ))
    
    fig_val.add_trace(go.Bar(
        name='NAV',
        x=['Stock Price', 'Family Stake Value'],
        y=[nav_per_share, nav_per_share * shares_outstanding * family_ownership / 100],
        marker_color='lightblue',
        text=[f'${nav_per_share:.2f}', f'${nav_per_share * shares_outstanding * family_ownership / 100:.0f}M'],
        textposition='outside'
    ))
    
    fig_val.update_layout(
        barmode='group',
        height=400,
        title="Comparative Valuation Analysis",
        yaxis_title="Value",
        showlegend=True
    )
    st.plotly_chart(fig_val, use_container_width=True)

with tab2:
    st.header("Strategic Options Analysis")
    
    # Calculate total investment needed
    total_investment = immediate_debt_payment + working_capital_needs + capacity_expansion
    
    st.info(f"**Total Capital Required: ${total_investment:.0f}M** (Debt: ${immediate_debt_payment:.0f}M + WC: ${working_capital_needs:.0f}M + CapEx: ${capacity_expansion:.0f}M)")
    
    # Option 1: Family Investment (Continue Operations)
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.subheader("🏭 Option 1: Family Investment")
        st.markdown("**Continue independently with family capital**")
        
        # Success scenario
        success_value = family_stake_intrinsic
        failure_value = family_stake_market * 0.5  # Assume 50% loss in failure
        expected_value_invest = (turnaround_probability/100) * success_value + (1-turnaround_probability/100) * failure_value - total_investment
        
        st.metric("Investment Required", f"${total_investment:.0f}M")
        st.metric("Success Value (3Y)", f"${success_value:.0f}M")
        st.metric("Failure Value", f"${failure_value:.0f}M")
        st.metric("Success Probability", f"{turnaround_probability}%")
        st.metric("Expected Value", f"${expected_value_invest:.0f}M")
        st.metric("Expected Return", f"{(expected_value_invest/total_investment):.1f}x" if total_investment > 0 else "N/A")
    
    with col2:
        st.subheader("🤝 Option 2: Strategic Partner")
        st.markdown("**Sell to strategic partner (e.g., Interbrew)**")
        
        # Partner valuation with premium
        partner_offer = family_stake_market * (1 + partner_premium/100)
        partner_total_value = partner_offer + partner_synergies
        
        st.metric("Current Stake Value", f"${family_stake_market:.0f}M")
        st.metric("Premium Offered", f"{partner_premium}%")
        st.metric("Partner Offer", f"${partner_offer:.0f}M")
        st.metric("Expected Synergies", f"${partner_synergies:.0f}M")
        st.metric("Total Value Created", f"${partner_total_value:.0f}M")
        st.metric("Immediate Liquidity", "✅ Yes", delta="No investment needed")
    
    with col3:
        st.subheader("🚪 Option 3: Exit Now")
        st.markdown("**Liquidate position at current market price**")
        
        exit_value = family_stake_market
        opportunity_cost = family_stake_intrinsic - family_stake_market
        
        st.metric("Exit Value", f"${exit_value:.0f}M")
        st.metric("vs Intrinsic Value", f"-${opportunity_cost:.0f}M")
        st.metric("Immediate Liquidity", "✅ Yes")
        st.metric("Future Upside", "❌ None")
        st.metric("Risk", "None")
        st.metric("Control", "Lost")
    
    # Comparison chart
    st.subheader("Strategic Options Comparison")
    
    options_data = pd.DataFrame({
        'Option': ['Family Investment\n(Success)', 'Family Investment\n(Expected)', 
                   'Strategic Partner', 'Exit Now'],
        'Value': [success_value - total_investment, expected_value_invest, 
                  partner_offer, exit_value],
        'Investment': [total_investment, total_investment, 0, 0],
        'Risk': ['High', 'High', 'Low', 'None']
    })
    
    fig_options = go.Figure()
    
    fig_options.add_trace(go.Bar(
        x=options_data['Option'],
        y=options_data['Value'],
        name='Net Value',
        marker_color=['green', 'orange', 'blue', 'red'],
        text=[f'${v:.0f}M' for v in options_data['Value']],
        textposition='outside'
    ))
    
    fig_options.update_layout(
        height=400,
        title="Expected Value by Strategic Option",
        yaxis_title="Expected Value ($M)",
        showlegend=False
    )
    st.plotly_chart(fig_options, use_container_width=True)

with tab3:
    st.header("Decision Tree Analysis")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        # Create decision tree visualization
        fig_tree = go.Figure()
        
        # Decision node
        fig_tree.add_trace(go.Scatter(
            x=[0], y=[0.5],
            mode='markers+text',
            marker=dict(size=20, color='yellow', line=dict(width=2, color='black')),
            text=['Decision'],
            textposition='top center',
            showlegend=False
        ))
        
        # Option branches
        # Family Investment branch
        fig_tree.add_trace(go.Scatter(
            x=[0, 0.5, 1], y=[0.5, 0.8, 0.9],
            mode='lines+markers+text',
            line=dict(color='green', width=2),
            marker=dict(size=15, color='green'),
            text=['', 'Invest', f'Success ({turnaround_probability}%)'],
            textposition='top center',
            name='Family Investment'
        ))
        
        fig_tree.add_trace(go.Scatter(
            x=[0.5, 1], y=[0.8, 0.7],
            mode='lines+markers+text',
            line=dict(color='green', width=1, dash='dash'),
            marker=dict(size=15, color='lightgreen'),
            text=['', f'Failure ({100-turnaround_probability}%)'],
            textposition='bottom center',
            showlegend=False
        ))
        
        # Strategic Partner branch
        fig_tree.add_trace(go.Scatter(
            x=[0, 0.5, 1], y=[0.5, 0.5, 0.5],
            mode='lines+markers+text',
            line=dict(color='blue', width=2),
            marker=dict(size=15, color='blue'),
            text=['', 'Partner', 'Certain'],
            textposition='top center',
            name='Strategic Partner'
        ))
        
        # Exit branch
        fig_tree.add_trace(go.Scatter(
            x=[0, 0.5, 1], y=[0.5, 0.2, 0.1],
            mode='lines+markers+text',
            line=dict(color='red', width=2),
            marker=dict(size=15, color='red'),
            text=['', 'Exit', 'Immediate'],
            textposition='bottom center',
            name='Exit Now'
        ))
        
        # Add value annotations
        fig_tree.add_annotation(x=1.1, y=0.9, text=f"${success_value - total_investment:.0f}M", showarrow=False)
        fig_tree.add_annotation(x=1.1, y=0.7, text=f"${failure_value - total_investment:.0f}M", showarrow=False)
        fig_tree.add_annotation(x=1.1, y=0.5, text=f"${partner_offer:.0f}M", showarrow=False)
        fig_tree.add_annotation(x=1.1, y=0.1, text=f"${exit_value:.0f}M", showarrow=False)
        
        fig_tree.update_layout(
            height=500,
            title="Decision Tree with Expected Values",
            xaxis=dict(showgrid=False, zeroline=False, visible=False),
            yaxis=dict(showgrid=False, zeroline=False, visible=False),
            showlegend=True
        )
        st.plotly_chart(fig_tree, use_container_width=True)
    
    with col2:
        st.subheader("Expected Values")
        
        ev_data = pd.DataFrame({
            'Decision': ['Family Investment', 'Strategic Partner', 'Exit Now'],
            'Expected Value': [expected_value_invest, partner_offer, exit_value],
            'Certainty': [f'{turnaround_probability}%', '100%', '100%'],
            'Time to Value': ['3 years', 'Immediate', 'Immediate']
        })
        
        st.dataframe(ev_data, hide_index=True)
        
        # Recommendation
        best_ev = max(expected_value_invest, partner_offer, exit_value)
        if best_ev == expected_value_invest:
            recommendation = "Family Investment"
            color = "green"
        elif best_ev == partner_offer:
            recommendation = "Strategic Partner"
            color = "blue"
        else:
            recommendation = "Exit Now"
            color = "red"
        
        st.success(f"**Recommended Decision:** {recommendation}")
        st.metric("Maximum Expected Value", f"${best_ev:.0f}M")

with tab4:
    st.header("Sensitivity Analysis")
    
    # Two-way sensitivity: Success Probability vs EBITDA Multiple
    st.subheader("Family Investment Sensitivity")
    
    prob_range = range(40, 81, 10)
    mult_range = range(6, 11)
    
    sensitivity_matrix = []
    for mult in mult_range:
        row = []
        for prob in prob_range:
            ev_intrinsic = ebitda_2003 * mult - total_debt
            family_value = ev_intrinsic * (family_ownership/100)
            expected = (prob/100) * family_value + (1-prob/100) * failure_value - total_investment
            row.append(expected)
        sensitivity_matrix.append(row)
    
    fig_heat = go.Figure(data=go.Heatmap(
        z=sensitivity_matrix,
        x=[f'{p}%' for p in prob_range],
        y=[f'{m}x' for m in mult_range],
        colorscale='RdYlGn',
        text=[[f'${v:.0f}M' for v in row] for row in sensitivity_matrix],
        texttemplate='%{text}',
        textfont={"size": 10},
        colorbar=dict(title="Expected Value ($M)")
    ))
    
    fig_heat.update_layout(
        title="Expected Value Sensitivity: Success Probability vs EBITDA Multiple",
        xaxis_title="Success Probability",
        yaxis_title="EBITDA Multiple",
        height=400
    )
    st.plotly_chart(fig_heat, use_container_width=True)
    
    # Break-even analysis
    st.subheader("Break-even Analysis")
    
    col1, col2 = st.columns(2)
    
    with col1:
        # Calculate break-even stock price for family investment
        breakeven_price = (total_investment / (family_ownership/100)) / shares_outstanding
        
        st.metric("Break-even Stock Price", f"${breakeven_price:.2f}")
        st.metric("Current Price", f"${current_stock_price:.2f}")
        st.metric("Required Appreciation", f"{((breakeven_price/current_stock_price) - 1) * 100:.1f}%")
    
    with col2:
        # Calculate minimum success probability needed
        min_prob = (total_investment / (family_stake_intrinsic - failure_value + total_investment)) * 100
        
        st.metric("Minimum Success Probability", f"{min_prob:.1f}%")
        st.metric("Current Assumption", f"{turnaround_probability}%")
        st.metric("Safety Margin", f"{turnaround_probability - min_prob:.1f}%")

# Executive Summary at the bottom
st.markdown("---")
st.header("📋 Executive Summary & Recommendation")

col1, col2, col3 = st.columns(3)

with col1:
    st.subheader("Current Situation")
    st.markdown(f"""
    - Stock trading at **${current_stock_price:.2f}** vs NAV of **${nav_per_share:.2f}**
    - Market undervaluation: **{abs(discount_to_nav):.1f}%**
    - Family stake: **{family_ownership}%** worth **${family_stake_market:.0f}M**
    - Capital needed: **${total_investment:.0f}M**
    """)

with col2:
    st.subheader("Key Considerations")
    st.markdown(f"""
    - Intrinsic value potential: **${family_stake_intrinsic:.0f}M**
    - Turnaround probability: **{turnaround_probability}%**
    - Strategic partner premium: **{partner_premium}%**
    - Time to realize value: **3 years** (if investing)
    """)

with col3:
    st.subheader("Recommendation")
    if expected_value_invest > partner_offer and expected_value_invest > exit_value:
        st.success("**Proceed with Family Investment**")
        st.markdown(f"""
        - Expected return: **{(expected_value_invest/total_investment):.1f}x**
        - Maintains control
        - Aligns with original vision
        """)
    elif partner_offer > expected_value_invest and partner_offer > exit_value:
        st.info("**Accept Strategic Partner Offer**")
        st.markdown(f"""
        - Immediate value: **${partner_offer:.0f}M**
        - No additional capital required
        - Reduces risk exposure
        """)
    else:
        st.warning("**Consider Exit**")
        st.markdown(f"""
        - Preserve capital: **${exit_value:.0f}M**
        - Avoid further risk
        - Redeploy to better opportunities
        """)

# Footer
st.markdown("---")
st.caption("Analysis based on Sun Brewing (A) case - ISB PGPMAX Corporate Turnarounds Course")
st.caption("Note: This tool supports strategic decision-making considering market conditions, capital requirements, and risk tolerance")