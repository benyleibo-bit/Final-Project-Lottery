#!/usr/bin/env python
"""
Lottery Analysis Dashboard - Streamlit App
Comprehensive analysis of Israeli Lotto data with 16 SETs
"""
import streamlit as st
import pandas as pd
import numpy as np
from pathlib import Path
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from math import comb, log, ceil

# Page configuration
st.set_page_config(
    page_title="Lottery Analysis Dashboard",
    page_icon="🎰",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #1E88E5;
        text-align: center;
        margin-bottom: 2rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        border-radius: 10px;
        padding: 1rem;
        margin: 0.5rem 0;
    }
    .stMetric {
        background-color: #ffffff;
        border-radius: 10px;
        padding: 1rem;
        box-shadow: 0 2px 4px rgba(0,0,0,0.1);
    }
</style>
""", unsafe_allow_html=True)

# Data path
DATA_PATH = Path(__file__).parent

@st.cache_data
def load_data():
    """Load all data files"""
    matches_df = pd.read_csv(DATA_PATH / "Lottery_Sets_Matches.csv")
    sets_df = pd.read_excel(DATA_PATH / "SETS data.xlsx")
    lotto_df = pd.read_excel(DATA_PATH / "Lotto Results till 03-12-2025.xlsx", header=1)
    return matches_df, sets_df, lotto_df

@st.cache_data
def get_sets_info(sets_df):
    """Extract SET information"""
    sets_info = {}
    for idx, row in sets_df.iterrows():
        set_name = row['SET Name']
        if pd.isna(set_name):
            continue
        numbers = []
        for col in sets_df.columns[1:-1]:
            val = row[col]
            if pd.notna(val):
                try:
                    numbers.append(int(val))
                except:
                    pass
        if numbers:
            sets_info[set_name] = sorted(numbers)
    return sets_info

def calculate_probability(N, k):
    """Calculate hypergeometric probability"""
    total_combinations = comb(37, 6)
    if k == 5:
        prob = (comb(N, 5) * comb(37 - N, 1)) / total_combinations
    else:  # k == 6
        prob = (comb(N, 6) * comb(37 - N, 0)) / total_combinations
    return prob

def calculate_tickets_needed(prob, target_prob=0.5):
    """Calculate tickets needed for target probability"""
    if prob <= 0:
        return float('inf')
    n = log(1 - target_prob) / log(1 - prob)
    return ceil(n)

# Load data
try:
    matches_df, sets_df, lotto_df = load_data()
    sets_info = get_sets_info(sets_df)
    set_cols = [col for col in matches_df.columns if col.startswith('SET')]
except Exception as e:
    st.error(f"Error loading data: {e}")
    st.stop()

# Header
st.markdown('<h1 class="main-header">🎰 Lottery Analysis Dashboard</h1>', unsafe_allow_html=True)
st.markdown("### Israeli Lotto Analysis with 16 SETs (תבניות)")

# Sidebar
st.sidebar.header("🎛️ Settings")
selected_sets = st.sidebar.multiselect(
    "Select SETs to display:",
    options=set_cols,
    default=['SET3', 'SET15', 'SET16', 'SET11']
)

analysis_type = st.sidebar.selectbox(
    "Analysis Type:",
    ["Overview", "SET Comparison", "Probability Calculator", "Historical Trends", "Recommendations", "Manual Lottery Checker", "SET Visual Grid"]
)

# Main content
if analysis_type == "Overview":
    st.header("📊 Overview")
    
    # Key metrics
    col1, col2, col3, col4 = st.columns(4)
    with col1:
        st.metric("Total Number of Lotteries", f"{len(matches_df):,}")
    with col2:
        st.metric("Number of SETs", len(set_cols))
    with col3:
        total_6_matches = sum(len(matches_df[matches_df[col] == 6]) for col in set_cols)
        st.metric("Total 6-Matches", total_6_matches)
    with col4:
        total_5_matches = sum(len(matches_df[matches_df[col] == 5]) for col in set_cols)
        st.metric("Total 5-Matches", total_5_matches)
    
    st.divider()
    
    # Statistics table
    st.subheader("📈 Statistics per SET")
    
    stats_data = []
    for col in set_cols:
        N = len(sets_info.get(col, []))
        count_5 = len(matches_df[matches_df[col] == 5])
        count_6 = len(matches_df[matches_df[col] == 6])
        mean = matches_df[col].mean()
        p5 = calculate_probability(N, 5) * 100 if N > 0 else 0
        p6 = calculate_probability(N, 6) * 100 if N > 0 else 0
        
        stats_data.append({
            'SET': col,
            'Numbers in SET': N,
            'Mean Matches': round(mean, 2),
            '5-Matches': count_5,
            '6-Matches': count_6,
            'P(5) Theoretical %': round(p5, 2),
            'P(6) Theoretical %': round(p6, 3),
            'Actual 5 %': round(count_5 / len(matches_df) * 100, 2),
            'Actual 6 %': round(count_6 / len(matches_df) * 100, 3)
        })
    
    stats_df = pd.DataFrame(stats_data)
    styled_stats = stats_df.style.set_table_styles([
        {'selector': 'th', 'props': [('text-align', 'center')]},
        {'selector': 'td', 'props': [('text-align', 'center')]}
    ])
    st.write(styled_stats.hide(axis='index').to_html(), unsafe_allow_html=True)
    
    # Bar chart for 5 and 6 matches
    st.subheader("📊 5 and 6 Matches by SET")
    
    fig = make_subplots(rows=1, cols=2, subplot_titles=("5 Matches", "6 Matches"))
    
    fig.add_trace(
        go.Bar(x=stats_df['SET'], y=stats_df['5-Matches'], name="5 Matches", marker_color='#1E88E5'),
        row=1, col=1
    )
    fig.add_trace(
        go.Bar(x=stats_df['SET'], y=stats_df['6-Matches'], name="6 Matches", marker_color='#43A047'),
        row=1, col=2
    )
    
    fig.update_layout(height=400, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

elif analysis_type == "SET Comparison":
    st.header("🔄 SET Comparison")
    
    if len(selected_sets) < 2:
        st.warning("Please select at least 2 SETs from the sidebar for comparison.")
    else:
        # Distribution comparison
        st.subheader("Match Distribution Comparison")
        
        fig = go.Figure()
        for set_name in selected_sets:
            value_counts = matches_df[set_name].value_counts().sort_index()
            fig.add_trace(go.Bar(
                x=value_counts.index,
                y=value_counts.values,
                name=set_name,
                text=value_counts.values,
                textposition='auto'
            ))
        
        fig.update_layout(
            barmode='group',
            xaxis_title="Number of Matches",
            yaxis_title="Frequency",
            height=500
        )
        st.plotly_chart(fig, use_container_width=True)

elif analysis_type == "Probability Calculator":
    st.header("🧮 Probability Calculator")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Standard Lottery Probability")
        total_comb = comb(37, 6)
        p5_std = (comb(6, 5) * comb(31, 1)) / total_comb
        p6_std = 1 / total_comb
        
        st.metric("Total Combinations", f"{total_comb:,}")
        st.metric("P(5 matches)", f"{p5_std:.6%}")
        st.metric("P(6 matches)", f"{p6_std:.8%}")
        st.metric("Odds for 6 matches", f"1 in {total_comb:,}")
    
    with col2:
        st.subheader("SET-based Probability")
        selected_set = st.selectbox("Select SET:", set_cols)
        N = len(sets_info.get(selected_set, []))
        
        if N > 0:
            p5_set = calculate_probability(N, 5)
            p6_set = calculate_probability(N, 6)
            
            st.metric("Numbers in SET", N)
            st.metric("P(5 matches)", f"{p5_set:.4%}")
            st.metric("P(6 matches)", f"{p6_set:.4%}")
            
            # Improvement over standard
            st.success(f"5-match probability is {p5_set/p5_std:.0f}x higher than standard!")
            st.success(f"6-match probability is {p6_set/p6_std:.0f}x higher than standard!")
    
    st.divider()
    
    # Tickets needed calculator
    st.subheader("🎫 Tickets Needed to win for Target Probability %")
    
    target_prob_pct = st.slider("Target probability %:", 10, 99, 50, 1)
    target_prob = target_prob_pct / 100  # Convert to decimal
    
    # Ticket price
    TICKET_PRICE = 3  # NIS per ticket
    
    tickets_data = []
    for col in set_cols:
        N = len(sets_info.get(col, []))
        if N > 0:
            p5 = calculate_probability(N, 5)
            p6 = calculate_probability(N, 6)
            tickets_5 = calculate_tickets_needed(p5, target_prob)
            tickets_6 = calculate_tickets_needed(p6, target_prob)
            cost_5 = tickets_5 * TICKET_PRICE
            cost_6 = tickets_6 * TICKET_PRICE
            
            tickets_data.append({
                'SET': col,
                'N': N,
                f'Tickets P(5)': tickets_5,
                f'Cost P(5) (₪)': f"{cost_5:,}",
                f'Tickets P(6)': tickets_6,
                f'Cost P(6) (₪)': f"{cost_6:,}"
            })
    
    tickets_df = pd.DataFrame(tickets_data)
    styled_tickets = tickets_df.style.set_table_styles([
        {'selector': 'th', 'props': [('text-align', 'center')]},
        {'selector': 'td', 'props': [('text-align', 'center')]}
    ])
    st.write(styled_tickets.hide(axis='index').to_html(), unsafe_allow_html=True)
    
    st.info(f"💰 **מחיר כרטיס לוטו: {TICKET_PRICE} ₪**")
    
    # Visualization
    fig = make_subplots(rows=1, cols=2, 
                        subplot_titles=(f"Tickets for {target_prob:.0%} P(5 matches)", 
                                       f"Tickets for {target_prob:.0%} P(6 matches)"))
    
    fig.add_trace(
        go.Bar(x=tickets_df['SET'], 
               y=tickets_df['Tickets P(5)'],
               marker_color='#FF7043'),
        row=1, col=1
    )
    fig.add_trace(
        go.Bar(x=tickets_df['SET'], 
               y=tickets_df['Tickets P(6)'],
               marker_color='#AB47BC'),
        row=1, col=2
    )
    
    fig.update_layout(height=400, showlegend=False)
    st.plotly_chart(fig, use_container_width=True)

elif analysis_type == "Historical Trends":
    st.header("📈 Historical Trends")
    
    # Recent draws analysis
    n_recent = st.slider("Number of recent lotteries to analyze:", 10, 200, 50)
    
    recent_df = matches_df.head(n_recent)
    historical_df = matches_df
    
    # Comparison table
    st.subheader(f"Recent {n_recent} Lotteries vs All Time")
    
    comparison_data = []
    for col in set_cols:
        recent_mean = recent_df[col].mean()
        all_mean = historical_df[col].mean()
        diff = recent_mean - all_mean
        trend = "📈 UP" if diff > 0.1 else ("📉 DOWN" if diff < -0.1 else "➡️ SAME")
        
        comparison_data.append({
            'SET': col,
            'Recent Mean': round(recent_mean, 2),
            'All Time Mean': round(all_mean, 2),
            'Difference': round(diff, 2),
            'Trend': trend
        })
    
    comparison_df = pd.DataFrame(comparison_data)
    styled_comparison = comparison_df.style.set_table_styles([
        {'selector': 'th', 'props': [('text-align', 'center')]},
        {'selector': 'td', 'props': [('text-align', 'center')]}
    ])
    st.write(styled_comparison.hide(axis='index').to_html(), unsafe_allow_html=True)
    
    # Trend visualization
    st.subheader("Trend Comparison")
    
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=comparison_df['SET'],
        y=comparison_df['Recent Mean'],
        name='Recent',
        marker_color='#1E88E5'
    ))
    fig.add_trace(go.Bar(
        x=comparison_df['SET'],
        y=comparison_df['All Time Mean'],
        name='All Time',
        marker_color='#78909C'
    ))
    
    fig.update_layout(barmode='group', height=400)
    st.plotly_chart(fig, use_container_width=True)
    
    # Rolling average
    st.subheader("Rolling Average Over Time")
    
    selected_set_trend = st.selectbox("Select SET for trend:", set_cols)
    window = st.slider("Rolling window:", 10, 100, 50)
    
    rolling_data = matches_df[selected_set_trend].rolling(window=window).mean()
    
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        y=rolling_data.values[::-1],
        mode='lines',
        name=f'{selected_set_trend} Rolling Avg',
        line=dict(color='#1E88E5', width=2)
    ))
    fig.add_hline(y=matches_df[selected_set_trend].mean(), 
                  line_dash="dash", 
                  line_color="red",
                  annotation_text="Overall Mean")
    
    fig.update_layout(
        xaxis_title="Lotteries (oldest to newest)",
        yaxis_title="Average Matches",
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)

elif analysis_type == "Recommendations":
    st.header("💡 Recommendations")
    
    # Calculate scores for each SET
    scores = []
    for col in set_cols:
        N = len(sets_info.get(col, []))
        count_5 = len(matches_df[matches_df[col] == 5])
        count_6 = len(matches_df[matches_df[col] == 6])
        mean = matches_df[col].mean()
        
        # Calculate theoretical probabilities
        p5_theo = calculate_probability(N, 5) if N > 0 else 0
        p6_theo = calculate_probability(N, 6) if N > 0 else 0
        
        # Actual frequencies
        p5_actual = count_5 / len(matches_df)
        p6_actual = count_6 / len(matches_df)
        
        # Performance ratio (actual vs theoretical)
        ratio_5 = (p5_actual / p5_theo) if p5_theo > 0 else 0
        ratio_6 = (p6_actual / p6_theo) if p6_theo > 0 else 0
        
        # Combined score
        score = (ratio_5 * 0.4 + ratio_6 * 0.6) * mean
        
        scores.append({
            'SET': col,
            'Score': round(score, 3),
            'Mean': round(mean, 2),
            '5-Match Ratio': round(ratio_5, 2),
            '6-Match Ratio': round(ratio_6, 2),
            'Total 5+6': count_5 + count_6
        })
    
    scores_df = pd.DataFrame(scores).sort_values('Score', ascending=False)
    
    # Top recommendations
    st.subheader("🏆 SET Rankings")
    
    col1, col2, col3 = st.columns(3)
    
    with col1:
        st.success(f"🥇 Best SET: **{scores_df.iloc[0]['SET']}**")
        st.write(f"Score: {scores_df.iloc[0]['Score']}")
    
    with col2:
        st.info(f"🥈 Second: **{scores_df.iloc[1]['SET']}**")
        st.write(f"Score: {scores_df.iloc[1]['Score']}")
    
    with col3:
        st.warning(f"🥉 Third: **{scores_df.iloc[2]['SET']}**")
        st.write(f"Score: {scores_df.iloc[2]['Score']}")
    
    st.divider()
    
    # Full ranking table
    st.subheader("Full Rankings")
    styled_scores = scores_df.style.set_table_styles([
        {'selector': 'th', 'props': [('text-align', 'center')]},
        {'selector': 'td', 'props': [('text-align', 'center')]}
    ])
    st.write(styled_scores.hide(axis='index').to_html(), unsafe_allow_html=True)
    
    # Visualization
    fig = go.Figure()
    fig.add_trace(go.Bar(
        x=scores_df['SET'],
        y=scores_df['Score'],
        marker_color=px.colors.sequential.Blues_r[:len(scores_df)],
        text=scores_df['Score'].round(2),
        textposition='auto'
    ))
    
    fig.update_layout(
        title="SET Performance Score",
        xaxis_title="SET",
        yaxis_title="Score",
        height=400
    )
    st.plotly_chart(fig, use_container_width=True)
    
    # Key insights
    st.subheader("📌 Key Insights")
    
    best_set = scores_df.iloc[0]['SET']
    worst_set = scores_df.iloc[-1]['SET']
    
    insights = [
        f"✅ **{best_set}** shows the best overall performance based on historical data",
        f"⚠️ **{worst_set}** has the lowest performance score",
        f"📊 SETs with 16 numbers (SET1-4) have higher theoretical probabilities",
        f"📈 Consider combining numbers from top-performing SETs for better chances",
        f"🎯 Remember: Lottery is still random - use this analysis as guidance only"
    ]
    
    for insight in insights:
        st.write(insight)

elif analysis_type == "Manual Lottery Checker":
    st.header("🔢 Manual Lottery Checker")
    st.markdown("Enter 6 lottery numbers from any draw to check how they match against all 16 SETs")
    
    # Input section
    st.subheader("📝 Enter Lottery Information")
    
    # Choose input method
    input_method = st.radio(
        "בחר שיטת הזנה / Choose input method:",
        ["בחר מקובץ הגרלות / Select from Lottery File", "הזנה ידנית / Manual Input"],
        horizontal=True
    )
    
    if input_method == "בחר מקובץ הגרלות / Select from Lottery File":
        # Get available lottery numbers from file
        available_lotteries = lotto_df[['Lottery No', 'Lottery Date', 'NU1', 'NU2', 'NU3', 'NU4', 'NU5', 'NU6']].dropna(subset=['Lottery No'])
        available_lotteries = available_lotteries[available_lotteries['Lottery No'].between(2260, 3873)]
        lottery_options = available_lotteries['Lottery No'].astype(int).tolist()
        
        col1, col2 = st.columns([1, 3])
        
        with col1:
            selected_lottery = st.selectbox(
                "בחר מספר הגרלה / Select Lottery Number:",
                options=sorted(lottery_options, reverse=True),
                index=0
            )
            # Get the selected lottery data
            selected_row = available_lotteries[available_lotteries['Lottery No'] == selected_lottery].iloc[0]
            draw_number = int(selected_lottery)
            st.info(f"📅 תאריך: {selected_row['Lottery Date']}")
        
        with col2:
            st.write("מספרי ההגרלה שנבחרו / Selected lottery numbers:")
            numbers = [int(selected_row[f'NU{i+1}']) for i in range(6)]
            num_cols = st.columns(6)
            for i, col in enumerate(num_cols):
                with col:
                    st.markdown(f"""
                    <div style='background-color: #4CAF50; color: white; border-radius: 10px; 
                                padding: 10px; text-align: center; font-size: 20px; font-weight: bold;'>
                        {numbers[i]}
                    </div>
                    """, unsafe_allow_html=True)
    
    else:  # Manual Input
        col1, col2 = st.columns([1, 3])
        
        with col1:
            draw_number = st.number_input("Lottery Number:", min_value=1, max_value=99999, value=3873, step=1)
            draw_date = st.date_input("Lottery Date (optional):")
        
        with col2:
            st.write("Enter 6 numbers (1-37):")
            num_cols = st.columns(6)
            numbers = []
            for i, col in enumerate(num_cols):
                with col:
                    num = st.number_input(f"NU{i+1}", min_value=1, max_value=37, value=1+i*6, key=f"num_{i}")
                    numbers.append(num)
    
    # Check button
    st.markdown("")
    check_button = st.button("🔍 בדוק מספרים / Check Numbers", type="primary", use_container_width=True)
    
    # Validate numbers
    if len(set(numbers)) != 6:
        st.error("⚠️ All 6 numbers must be unique!")
    elif check_button:
        lottery_numbers = set(numbers)
        
        st.divider()
        
        # Display entered numbers
        st.subheader("🎱 Your Numbers")
        num_display_cols = st.columns(6)
        for i, (col, num) in enumerate(zip(num_display_cols, sorted(numbers))):
            with col:
                st.markdown(f"""
                <div style='background-color: #1E88E5; color: white; border-radius: 50%; 
                            width: 60px; height: 60px; display: flex; align-items: center; 
                            justify-content: center; font-size: 24px; font-weight: bold; margin: auto;'>
                    {num}
                </div>
                """, unsafe_allow_html=True)
        
        st.divider()
        
        # Check against all SETs
        st.subheader("📊 Results - Matches per SET")
        
        results_data = []
        for set_name in set_cols:
            set_numbers = set(sets_info.get(set_name, []))
            matches = len(lottery_numbers.intersection(set_numbers))
            matching_nums = sorted(lottery_numbers.intersection(set_numbers))
            
            results_data.append({
                'SET': set_name,
                'Numbers in SET': len(set_numbers),
                'Matches': matches,
                'Matching Numbers': ', '.join(map(str, matching_nums)) if matching_nums else '-',
                'Match Rate': f"{matches}/6 ({matches/6*100:.1f}%)"
            })
        
        results_df = pd.DataFrame(results_data)
        
        # Highlight best matches
        best_matches = results_df['Matches'].max()
        
        # Summary metrics
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Lottery Number", draw_number)
        with col2:
            st.metric("Best Match", f"{best_matches}/6")
        with col3:
            sets_with_best = len(results_df[results_df['Matches'] == best_matches])
            st.metric("SETs with Best Match", sets_with_best)
        with col4:
            avg_matches = results_df['Matches'].mean()
            st.metric("Average Matches", f"{avg_matches:.2f}")
        
        # Show SETs with 5 or 6 matches
        sets_with_6 = results_df[results_df['Matches'] == 6]['SET'].tolist()
        sets_with_5 = results_df[results_df['Matches'] == 5]['SET'].tolist()
        
        if sets_with_6:
            st.success(f"🎯 **6 התאמות נמצאו ב:** {', '.join(sets_with_6)}")
        if sets_with_5:
            st.info(f"⭐ **5 התאמות נמצאו ב:** {', '.join(sets_with_5)}")
        if not sets_with_6 and not sets_with_5:
            st.warning("⚠️ לא נמצאו SETs עם 5 או 6 התאמות")
        
        st.divider()
        
        # Results table with color coding
        st.subheader("📋 Detailed Results")
        
        # Style the dataframe
        def highlight_matches(val):
            if val == 6:
                return 'background-color: #4CAF50; color: white; font-weight: bold'
            elif val == 5:
                return 'background-color: #8BC34A; color: white; font-weight: bold'
            elif val == 4:
                return 'background-color: #CDDC39; font-weight: bold'
            elif val == 3:
                return 'background-color: #FFEB3B'
            elif val >= 1:
                return 'background-color: #FFF9C4'
            return ''
        
        styled_df = results_df.style.applymap(highlight_matches, subset=['Matches']).set_table_styles([
            {'selector': 'th', 'props': [('text-align', 'center')]},
            {'selector': 'td', 'props': [('text-align', 'center')]}
        ])
        st.write(styled_df.hide(axis='index').to_html(), unsafe_allow_html=True)
        
        # Visualization
        st.subheader("📊 Matches Visualization")
        
        # Bar chart
        colors = ['#4CAF50' if m == 6 else '#8BC34A' if m == 5 else '#CDDC39' if m == 4 
                  else '#FFEB3B' if m == 3 else '#FFF9C4' if m >= 1 else '#E0E0E0' 
                  for m in results_df['Matches']]
        
        fig = go.Figure()
        fig.add_trace(go.Bar(
            x=results_df['SET'],
            y=results_df['Matches'],
            marker_color=colors,
            text=results_df['Matches'],
            textposition='auto'
        ))
        
        fig.update_layout(
            title=f"Matches per SET for Lottery #{draw_number}",
            xaxis_title="SET",
            yaxis_title="Number of Matches",
            yaxis=dict(range=[0, 6.5], dtick=1),
            height=400
        )
        
        # Add reference lines
        fig.add_hline(y=6, line_dash="dash", line_color="green", annotation_text="Perfect (6)")
        fig.add_hline(y=5, line_dash="dot", line_color="orange", annotation_text="Excellent (5)")
        
        st.plotly_chart(fig, use_container_width=True)
        
        # Best SET details
        st.subheader("🏆 Best Matching SETs")
        
        best_sets = results_df[results_df['Matches'] == best_matches]
        for _, row in best_sets.iterrows():
            with st.expander(f"**{row['SET']}** - {row['Matches']} matches", expanded=True):
                set_nums = sets_info.get(row['SET'], [])
                
                col1, col2 = st.columns(2)
                with col1:
                    st.write(f"**SET contains {len(set_nums)} numbers:**")
                    st.write(', '.join(map(str, set_nums)))
                with col2:
                    st.write(f"**Matching numbers:**")
                    matching = row['Matching Numbers']
                    if matching != '-':
                        st.success(matching)
                    else:
                        st.warning("No matches")
        
        # Compare with historical
        st.divider()
        st.subheader("📈 Historical Comparison")
        
        comparison_data = []
        for set_name in set_cols:
            current_matches = results_df[results_df['SET'] == set_name]['Matches'].values[0]
            historical_mean = matches_df[set_name].mean()
            diff = current_matches - historical_mean
            
            comparison_data.append({
                'SET': set_name,
                'Current Lottery': current_matches,
                'Historical Mean': round(historical_mean, 2),
                'Difference': round(diff, 2),
                'Status': '📈 Above' if diff > 0.5 else ('📉 Below' if diff < -0.5 else '➡️ Average')
            })
        
        comparison_df = pd.DataFrame(comparison_data)
        st.dataframe(comparison_df, use_container_width=True, hide_index=True)
        
        # Pie chart for match distribution
        st.subheader("🥧 Match Distribution")
        
        match_counts = results_df['Matches'].value_counts().sort_index()
        
        fig = go.Figure(data=[go.Pie(
            labels=[f"{m} Matches" for m in match_counts.index],
            values=match_counts.values,
            hole=0.4,
            marker_colors=['#E0E0E0', '#FFF9C4', '#FFEB3B', '#CDDC39', '#8BC34A', '#4CAF50'][:len(match_counts)]
        )])
        
        fig.update_layout(
            title=f"Distribution of Matches Across 16 SETs",
            height=400
        )
        
        st.plotly_chart(fig, use_container_width=True)
    
    elif len(set(numbers)) == 6 and not check_button:
        # Show message to click the button
        st.info("👆 הכנס 6 מספרים ולחץ על כפתור **'בדוק מספרים'** לקבלת תוצאות הבדיקה")

elif analysis_type == "SET Visual Grid":
    st.header("🎯 SET Visual Grid -    תבניות בצורה גרפית  ")
    st.markdown("בחר סט לצפייה בתצוגה הגרפית של המספרים על גבי טופס הלוטו")
    
    # SET selection - moved to the left using columns
    col_select, col_empty = st.columns([1, 3])
    with col_select:
        selected_set = st.selectbox(
            "בחר סט להצגה / Select SET:",
            options=list(sets_info.keys()),
            index=0
        )
    
    # Get SET numbers
    set_numbers = set(sets_info.get(selected_set, []))
    
    # Display SET info
    col1, col2 = st.columns(2)
    with col1:
        st.metric(selected_set, f"{len(set_numbers)} מספרים")
    with col2:
        sorted_nums = sorted(set_numbers)
        half = len(sorted_nums) // 2 + len(sorted_nums) % 2
        row1 = ', '.join(map(str, sorted_nums[:half]))
        row2 = ', '.join(map(str, sorted_nums[half:]))
        st.markdown(f"""
        <div style='font-size: 18px; font-weight: bold;'>
            <div>מספרים בסט:</div>
            <div style='color: #1E88E5; font-size: 20px;'>{row1}</div>
            <div style='color: #1E88E5; font-size: 20px;'>{row2}</div>
        </div>
        """, unsafe_allow_html=True)
    
    st.divider()
    
    # Create the lottery form grid (7 columns x 6 rows = 42 cells, using 37)
    st.subheader(f"📋 טופס לוטו - {selected_set}")
    
    # Generate HTML for the lottery form grid matching the real form layout
    # Using CSS Grid for perfect alignment
    # Row 1: Header (spans 3 columns) + numbers 1-7
    # Rows 2-4: Numbers 8-17, 18-27, 28-37 (10 numbers each)
    
    grid_html = """
    <style>
        .lotto-form {
            background: linear-gradient(135deg, #ffcccc 0%, #ffe6e6 100%);
            border: 3px solid #cc0000;
            border-radius: 12px;
            padding: 15px;
            max-width: 550px;
            margin: 20px auto;
        }
        .lotto-grid {
            display: grid;
            grid-template-columns: repeat(10, 45px);
            gap: 5px;
            justify-content: center;
        }
        .lotto-header {
            grid-column: span 3;
            background: linear-gradient(135deg, #cc0000 0%, #990000 100%);
            color: white;
            border-radius: 5px;
            font-weight: bold;
            font-size: 14px;
            display: flex;
            align-items: center;
            justify-content: center;
            height: 45px;
        }
        .lotto-cell {
            width: 45px;
            height: 45px;
            display: flex;
            flex-direction: column;
            align-items: center;
            justify-content: center;
            font-size: 16px;
            font-weight: bold;
            color: #cc0000;
            background-color: #fff5f5;
            border: 1px solid #cc9999;
            border-radius: 4px;
        }
        .lotto-cell .number {
            font-size: 16px;
            color: #cc0000;
        }
        .lotto-cell .checkbox {
            width: 25px;
            height: 15px;
            border: 1px solid #cc9999;
            border-radius: 3px;
            background-color: white;
            margin-top: 2px;
        }
        .lotto-cell.selected {
            background-color: #1E88E5;
            border-color: #0D47A1;
        }
        .lotto-cell.selected .number {
            color: white;
        }
        .lotto-cell.selected .checkbox {
            background-color: #1E88E5;
            border-color: white;
        }
    </style>
    <div class="lotto-form">
    <div class="lotto-grid">
    """
    
    # Row 1: Header (spans 3 columns) + numbers 1-7
    grid_html += f'<div class="lotto-header">▶ {selected_set}</div>'
    for num in range(1, 8):
        is_selected = num in set_numbers
        cell_class = "lotto-cell selected" if is_selected else "lotto-cell"
        grid_html += f'<div class="{cell_class}"><span class="number">{num}</span><div class="checkbox"></div></div>'
    
    # Row 2: numbers 8-17
    for num in range(8, 18):
        is_selected = num in set_numbers
        cell_class = "lotto-cell selected" if is_selected else "lotto-cell"
        grid_html += f'<div class="{cell_class}"><span class="number">{num}</span><div class="checkbox"></div></div>'
    
    # Row 3: numbers 18-27
    for num in range(18, 28):
        is_selected = num in set_numbers
        cell_class = "lotto-cell selected" if is_selected else "lotto-cell"
        grid_html += f'<div class="{cell_class}"><span class="number">{num}</span><div class="checkbox"></div></div>'
    
    # Row 4: numbers 28-37
    for num in range(28, 38):
        is_selected = num in set_numbers
        cell_class = "lotto-cell selected" if is_selected else "lotto-cell"
        grid_html += f'<div class="{cell_class}"><span class="number">{num}</span><div class="checkbox"></div></div>'
    
    grid_html += "</div></div>"  # Close lotto-grid and lotto-form
    
    st.markdown(grid_html, unsafe_allow_html=True)
    
    # Legend
    st.markdown("""
    <div style="display: flex; justify-content: center; gap: 30px; margin-top: 20px;">
        <div style="display: flex; align-items: center; gap: 8px;">
            <div style="width: 30px; height: 30px; background-color: #1E88E5; border-radius: 4px;"></div>
            <span>מספר בסט / Number in SET</span>
        </div>
        <div style="display: flex; align-items: center; gap: 8px;">
            <div style="width: 30px; height: 30px; background-color: #f5f5f5; border: 2px solid #333; border-radius: 4px;"></div>
            <span>מספר לא בסט / Number not in SET</span>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    st.divider()
    
    # Statistics for this SET
    st.subheader(f"📊 סטטיסטיקות {selected_set}")
    
    if selected_set in matches_df.columns:
        set_data = matches_df[selected_set]
        
        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("ממוצע התאמות / Mean Matches", f"{set_data.mean():.2f}")
        with col2:
            st.metric("התאמות 5 מספרים / 5 Matches", len(matches_df[matches_df[selected_set] == 5]))
        with col3:
            st.metric("התאמות 6 מספרים / 6 Matches", len(matches_df[matches_df[selected_set] == 6]))
        with col4:
            st.metric("סטיית תקן / Std Dev", f"{set_data.std():.2f}")
        
        # Distribution chart
        st.subheader("📈 התפלגות התאמות")
        match_dist = set_data.value_counts().sort_index()
        
        fig = go.Figure(data=[
            go.Bar(
                x=[f"{i} התאמות" for i in match_dist.index],
                y=match_dist.values,
                marker_color=['#E0E0E0', '#FFF9C4', '#FFEB3B', '#CDDC39', '#8BC34A', '#4CAF50', '#2E7D32'][:len(match_dist)]
            )
        ])
        fig.update_layout(
            title=f"התפלגות התאמות עבור {selected_set}",
            xaxis_title="מספר התאמות",
            yaxis_title="כמות הגרלות",
            height=400
        )
        st.plotly_chart(fig, use_container_width=True)
    
    # Compare all SETs visually
    st.divider()
    st.subheader("🔄 הצגת כל הסטים")
    
    if st.checkbox("הצג את כל הסטים בתצוגה מקוצרת", value=True):
        # Create a compact view of all SETs matching lotto form layout
        cols_per_row = 4
        set_names = list(sets_info.keys())
        
        for row_start in range(0, len(set_names), cols_per_row):
            cols = st.columns(cols_per_row)
            for i, col in enumerate(cols):
                set_idx = row_start + i
                if set_idx < len(set_names):
                    set_name = set_names[set_idx]
                    set_nums = set(sets_info[set_name])
                    with col:
                        st.markdown(f"**{set_name}** ({len(set_nums)} מספרים)")
                        # Mini grid using CSS Grid for perfect alignment
                        mini_html = "<div style='background:#ffe6e6;border:2px solid #cc0000;border-radius:5px;padding:5px;'>"
                        mini_html += "<div style='display:grid;grid-template-columns:repeat(10,18px);gap:2px;'>"
                        
                        # Row 1: Header (spans 3 cols) + 1-7
                        mini_html += f"<div style='grid-column:span 3;background:#cc0000;color:white;font-size:8px;display:flex;align-items:center;justify-content:center;border-radius:2px;height:18px;'>{set_name}</div>"
                        for num in range(1, 8):
                            bg = "#1E88E5" if num in set_nums else "#fff5f5"
                            txt = "white" if num in set_nums else "#cc0000"
                            mini_html += f"<div style='width:18px;height:18px;background:{bg};color:{txt};font-size:9px;display:flex;align-items:center;justify-content:center;border-radius:2px;border:1px solid #cc9999;'>{num}</div>"
                        
                        # Row 2: 8-17
                        for num in range(8, 18):
                            bg = "#1E88E5" if num in set_nums else "#fff5f5"
                            txt = "white" if num in set_nums else "#cc0000"
                            mini_html += f"<div style='width:18px;height:18px;background:{bg};color:{txt};font-size:9px;display:flex;align-items:center;justify-content:center;border-radius:2px;border:1px solid #cc9999;'>{num}</div>"
                        
                        # Row 3: 18-27
                        for num in range(18, 28):
                            bg = "#1E88E5" if num in set_nums else "#fff5f5"
                            txt = "white" if num in set_nums else "#cc0000"
                            mini_html += f"<div style='width:18px;height:18px;background:{bg};color:{txt};font-size:9px;display:flex;align-items:center;justify-content:center;border-radius:2px;border:1px solid #cc9999;'>{num}</div>"
                        
                        # Row 4: 28-37
                        for num in range(28, 38):
                            bg = "#1E88E5" if num in set_nums else "#fff5f5"
                            txt = "white" if num in set_nums else "#cc0000"
                            mini_html += f"<div style='width:18px;height:18px;background:{bg};color:{txt};font-size:9px;display:flex;align-items:center;justify-content:center;border-radius:2px;border:1px solid #cc9999;'>{num}</div>"
                        
                        mini_html += "</div></div>"
                        st.markdown(mini_html, unsafe_allow_html=True)
                        st.markdown("")

# Footer
st.divider()
st.markdown("---")
st.markdown("""
<div style='text-align: center; color: #666;'>
    <p>🎰 Lottery Analysis Dashboard | Built with Streamlit</p>
    <p>⚠️ Disclaimer: This analysis is for educational purposes only. Lottery is a game of chance.</p>
</div>
""", unsafe_allow_html=True)

