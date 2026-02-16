"""
Streamlit application for analyzing the Padel club market in Warsaw.
"""
import json
import math
import pandas as pd
import plotly.express as px
import folium
from streamlit_folium import st_folium
import streamlit as st

import data_generator

# Set page configuration
st.set_page_config(
    page_title="Warsaw Padel Market Analyzer",
    page_icon="🎾",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Load data function with caching
@st.cache_data
def load_data():
    """
    Loads competitor data from the local JSON file.
    Returns a Pandas DataFrame.
    """
    try:
        with open('competitors.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
        df = pd.DataFrame(data)
        # Ensure numeric columns are correct type and add total courts
        df['total_courts'] = df['courts_indoor'] + df['courts_outdoor']
        return df
    except FileNotFoundError:
        # Generate data if not found
        data_generator.generate_data()
        # Try loading again
        try:
            with open('competitors.json', 'r', encoding='utf-8') as f:
                data = json.load(f)
            df = pd.DataFrame(data)
            df['total_courts'] = df['courts_indoor'] + df['courts_outdoor']
            return df
        except Exception as e:
            st.error(f"Error generating data: {e}")
            return pd.DataFrame()
    except json.JSONDecodeError:
        st.error("Error decoding 'competitors.json'.")
        return pd.DataFrame()

def haversine(lat1, lon1, lat2, lon2):
    """
    Calculate the great circle distance between two points
    on the earth (specified in decimal degrees)
    """
    # Earth radius in km
    radius_earth_km = 6371

    # Convert decimal degrees to radians
    dlat = math.radians(lat2 - lat1)
    dlon = math.radians(lon2 - lon1)

    a = math.sin(dlat / 2)**2 + \
        math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2)**2
    c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))

    return radius_earth_km * c

def create_sidebar_filters(df):
    """
    Creates and returns the filtered dataframe based on sidebar inputs.
    """
    st.sidebar.header("Filter Competitors")

    # District Filter
    all_districts = sorted(df['district'].unique())
    selected_districts = st.sidebar.multiselect(
        "Select District(s)",
        options=all_districts,
        default=all_districts
    )

    # Court Type Filter
    court_type_options = ["Indoor", "Outdoor"]
    selected_court_types = st.sidebar.multiselect(
        "Select Court Type(s)",
        options=court_type_options,
        default=court_type_options
    )

    # Price Range Filter
    min_price = int(df['price_prime_time'].min())
    max_price = int(df['price_prime_time'].max())

    price_range = st.sidebar.slider(
        "Prime Time Price Range (PLN/hr)",
        min_value=min_price,
        max_value=max_price,
        value=(min_price, max_price)
    )

    # Apply Filters
    filtered_df = df[df['district'].isin(selected_districts)]
    filtered_df = filtered_df[
        (filtered_df['price_prime_time'] >= price_range[0]) &
        (filtered_df['price_prime_time'] <= price_range[1])
    ]

    # Filter logic for court type (if selected)
    if "Indoor" in selected_court_types and "Outdoor" not in selected_court_types:
        filtered_df = filtered_df[filtered_df['courts_indoor'] > 0]
    elif "Outdoor" in selected_court_types and "Indoor" not in selected_court_types:
        filtered_df = filtered_df[filtered_df['courts_outdoor'] > 0]
    elif not selected_court_types:
        # Empty if nothing selected.
        filtered_df = filtered_df.iloc[0:0]

    return filtered_df

def render_map_tab(filtered_df):
    """Renders the geospatial analysis tab."""
    st.header("Geospatial Analysis")

    if filtered_df.empty:
        st.info("No competitors match the selected filters.")
    else:
        # Map Center
        center_lat = filtered_df['lat'].mean()
        center_lon = filtered_df['lon'].mean()

        m = folium.Map(location=[center_lat, center_lon], zoom_start=11)

        for _, row in filtered_df.iterrows():
            # Color based on price
            if row['price_prime_time'] < 100:
                color = 'green'
            elif row['price_prime_time'] < 150:
                color = 'orange'
            else:
                color = 'red'

            # Size based on capacity (radius)
            radius = 5 + (row['total_courts'] * 1.5)

            popup_text = (
                f"<b>{row['name']}</b><br>"
                f"District: {row['district']}<br>"
                f"Courts: {row['total_courts']} "
                f"({row['courts_indoor']} In, {row['courts_outdoor']} Out)<br>"
                f"Prime Price: {row['price_prime_time']} PLN"
            )

            folium.CircleMarker(
                location=[row['lat'], row['lon']],
                radius=radius,
                popup=folium.Popup(popup_text, max_width=250),
                color=color,
                fill=True,
                fill_color=color,
                fill_opacity=0.7
            ).add_to(m)

        st_folium(m, width=800, height=500)

        st.markdown(
            "**Map Legend:** Green < 100 PLN, Orange < 150 PLN, Red >= 150 PLN. "
            "Size indicates capacity."
        )

def render_dashboard_tab(filtered_df):
    """Renders the market dashboard tab."""
    st.header("Market Dashboard")

    if filtered_df.empty:
        st.warning("No data available with current filters.")
    else:
        # Key Metrics
        col1, col2, col3 = st.columns(3)

        total_courts = filtered_df['total_courts'].sum()
        avg_prime = filtered_df['price_prime_time'].mean()
        avg_off_peak = filtered_df['price_off_peak'].mean()

        col1.metric("Total Padel Courts (Filtered)", int(total_courts))
        col2.metric("Avg Prime Time Price", f"{avg_prime:.2f} PLN")
        col3.metric("Avg Off-Peak Price", f"{avg_off_peak:.2f} PLN")

        st.divider()

        # Charts
        col_chart1, col_chart2 = st.columns(2)

        # Chart 1: Courts per Club
        fig_courts = px.bar(
            filtered_df,
            x='name',
            y=['courts_indoor', 'courts_outdoor'],
            title="Courts per Club",
            labels={'value': 'Number of Courts', 'name': 'Club Name'},
        )
        col_chart1.plotly_chart(fig_courts, use_container_width=True)

        # Chart 2: Price vs Distance
        # Warsaw Center: 52.2297, 21.0122 (Palace of Culture and Science approx)
        warsaw_center = (52.2297, 21.0122)

        # Use .copy() to avoid SettingWithCopyWarning
        plot_df = filtered_df.copy()

        plot_df['distance_from_center'] = plot_df.apply(
            lambda row: haversine(warsaw_center[0], warsaw_center[1], row['lat'], row['lon']),
            axis=1
        )

        fig_price_dist = px.scatter(
            plot_df,
            x='distance_from_center',
            y='price_prime_time',
            size='total_courts',
            color='district',
            hover_name='name',
            title="Prime Price vs. Distance from Center",
            labels={
                'distance_from_center': 'Distance (km)',
                'price_prime_time': 'Prime Price (PLN)'
            }
        )
        col_chart2.plotly_chart(fig_price_dist, use_container_width=True)

        st.divider()

        # Market Saturation (Courts per District)
        st.subheader("Market Saturation: Courts per District")
        district_counts = plot_df.groupby('district')['total_courts'].sum().reset_index()
        fig_district = px.bar(
            district_counts,
            x='district',
            y='total_courts',
            title="Total Courts by District",
            labels={'total_courts': 'Number of Courts', 'district': 'District'},
            text_auto=True
        )
        st.plotly_chart(fig_district, use_container_width=True)

def render_capex_inputs(col):
    """Renders CAPEX inputs."""
    with col:
        st.subheader("1. CAPEX Inputs")
        num_courts = st.number_input("Number of Courts", min_value=1, value=4, step=1)
        cost_per_court = st.number_input(
            "Cost per Court Installation (PLN)", value=150000, step=5000
        )
        construction_cost = st.number_input(
            "Hall Adaptation/Construction (PLN)", value=500000, step=10000
        )
        other_capex = st.number_input("Other Initial Costs (PLN)", value=50000, step=1000)

        total_capex = (num_courts * cost_per_court) + construction_cost + other_capex
        st.metric("Total CAPEX", f"{total_capex:,.0f} PLN")
    return num_courts, total_capex

def render_opex_inputs(col, num_courts):
    """Renders OPEX inputs."""
    with col:
        st.subheader("2. OPEX Inputs (Monthly)")
        facility_area = st.number_input("Facility Area (sqm)", value=num_courts*300, step=50)
        rent_per_sqm = st.number_input("Rent per sqm (PLN)", value=25, step=1)
        utilities = st.number_input(
            "Utilities (Heating/Electricity) (PLN)", value=8000, step=500
        )
        staff_costs = st.number_input("Staff Salaries (PLN)", value=15000, step=1000)
        other_opex = st.number_input("Other Monthly Costs (PLN)", value=2000, step=100)

        monthly_rent = facility_area * rent_per_sqm
        total_monthly_opex = monthly_rent + utilities + staff_costs + other_opex
        st.metric("Total Monthly OPEX", f"{total_monthly_opex:,.0f} PLN")
    return total_monthly_opex

def render_revenue_inputs(col, num_courts):
    """Renders Revenue inputs."""
    with col:
        st.subheader("3. Revenue Inputs")
        avg_hourly_rate = st.number_input("Average Hourly Rate (PLN)", value=100.0, step=5.0)
        hours_open = st.slider("Operating Hours per Day", 8, 24, 16)
        utilization_rate = st.slider("Daily Utilization Rate (%)", 0, 100, 40) / 100.0
        secondary_revenue = st.number_input(
            "Monthly Secondary Revenue (Shop/Bar) (PLN)", value=5000, step=500
        )

        # Revenue Calculation
        daily_capacity_hours = num_courts * hours_open
        daily_sold_hours = daily_capacity_hours * utilization_rate
        daily_court_revenue = daily_sold_hours * avg_hourly_rate
        monthly_court_revenue = daily_court_revenue * 30
        total_monthly_revenue = monthly_court_revenue + secondary_revenue

        st.metric("Proj. Monthly Revenue", f"{total_monthly_revenue:,.0f} PLN")
    return total_monthly_revenue

def render_financial_results(total_capex, total_monthly_opex, total_monthly_revenue):
    """Renders financial projections and charts."""
    st.divider()
    st.subheader("Financial Projections")

    monthly_profit = total_monthly_revenue - total_monthly_opex
    annual_profit = monthly_profit * 12

    # Avoid division by zero
    if monthly_profit > 0:
        break_even_months = total_capex / monthly_profit
        roi_annual = (annual_profit / total_capex) * 100
        break_even_display = f"{break_even_months:.1f} months ({break_even_months/12:.1f} years)"
        roi_display = f"{roi_annual:.1f}%"
    else:
        break_even_months = 0 # For chart logic (safe fallback)
        break_even_display = "Never (Negative Cash Flow)"
        roi_display = "N/A"


    res_col1, res_col2, res_col3 = st.columns(3)
    res_col1.metric(
        "Projected Monthly Profit",
        f"{monthly_profit:,.0f} PLN",
        delta=f"{monthly_profit:,.0f} PLN"
    )
    res_col2.metric("Break-Even Point", break_even_display)
    res_col3.metric("Annual ROI", roi_display)

    # Cumulative Cash Flow Chart
    if monthly_profit > 0:
        # Show up to 10 years (120 months) max
        max_months = min(max(int(break_even_months) + 24, 60), 120)
        months = list(range(0, max_months))

        cash_flows = [-total_capex + (monthly_profit * m) for m in months]

        cash_flow_df = pd.DataFrame({
            "Month": months,
            "Cumulative Cash Flow": cash_flows
        })

        fig_cf = px.line(
            cash_flow_df,
            x="Month",
            y="Cumulative Cash Flow",
            title="Projected Cumulative Cash Flow",
            markers=False
        )
        # Add horizontal line at 0
        fig_cf.add_hline(y=0, line_dash="dash", line_color="green", annotation_text="Break Even")

        st.plotly_chart(fig_cf, use_container_width=True)
    else:
        st.error("Operating at a loss. Adjust inputs to see break-even analysis.")

def render_calculator_tab():
    """Renders the feasibility and ROI calculator tab."""
    st.header("Feasibility & ROI Calculator")

    col1, col2, col3 = st.columns(3)

    num_courts, total_capex = render_capex_inputs(col1)
    total_monthly_opex = render_opex_inputs(col2, num_courts)
    total_monthly_revenue = render_revenue_inputs(col3, num_courts)

    render_financial_results(total_capex, total_monthly_opex, total_monthly_revenue)

def main():
    """Main function to run the application."""
    st.title("🎾 Warsaw Padel Market Analyzer")
    st.markdown("""
    Welcome to the comprehensive tool for analyzing the Padel club market in Warsaw.
    Use the tabs below to explore competitor locations, market statistics, and financial feasibility.
    """)

    # Load data
    df = load_data()

    if df.empty:
        st.warning("No data available to display.")
        return

    filtered_df = create_sidebar_filters(df)

    # Tabs
    tab1, tab2, tab3 = st.tabs(["Competitor Map", "Market Dashboard", "Feasibility Calculator"])

    with tab1:
        render_map_tab(filtered_df)

    with tab2:
        render_dashboard_tab(filtered_df)

    with tab3:
        render_calculator_tab()

if __name__ == "__main__":
    main()
