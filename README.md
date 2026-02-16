# Warsaw Padel Market Analyzer 🎾

## Overview

The **Warsaw Padel Market Analyzer** is a comprehensive Streamlit application designed to assist investors, club owners, and enthusiasts in analyzing the Padel club market in Warsaw, Poland. The tool provides interactive geospatial analysis, market statistics, and a financial feasibility calculator for new Padel club investments.

## Features

### 1. 🗺️ Competitor Map
- **Interactive Map:** Visualizes Padel club locations across Warsaw using Folium.
- **Custom Filters:** Filter competitors by District, Court Type (Indoor/Outdoor), and Price Range.
- **Visual Cues:** Markers are color-coded based on prime-time pricing (Green: <100 PLN, Orange: <150 PLN, Red: ≥150 PLN) and sized based on the number of courts.

### 2. 📊 Market Dashboard
- **Key Metrics:** Displays total courts, average prime-time prices, and average off-peak prices.
- **Charts & Graphs:**
    - **Courts per Club:** Bar chart comparison of indoor vs. outdoor courts for each facility.
    - **Price vs. Distance:** Scatter plot analyzing the relationship between pricing and distance from Warsaw city center.
    - **Market Saturation:** Analysis of court distribution by district.

### 3. 💰 Feasibility & ROI Calculator
- **Financial Modeling:** detailed input sections for CAPEX (Capital Expenditure), OPEX (Operating Expenditure), and Revenue projections.
- **Investment Metrics:** Automatically calculates:
    - Projected Monthly & Annual Profit
    - Break-Even Point (in months and years)
    - Annual ROI (Return on Investment)
- **Cash Flow Visualization:** Line chart projecting cumulative cash flow over up to 10 years.

## Installation

1. **Clone the repository:**
   ```bash
   git clone <repository_url>
   cd warsaw-padel-market-analyzer
   ```

2. **Create a virtual environment (optional but recommended):**
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

## Usage

1. **Generate Data:**
   The application relies on a `competitors.json` file. If it doesn't exist, generate it using the provided script:
   ```bash
   python data_generator.py
   ```

2. **Run the Application:**
   ```bash
   streamlit run app.py
   ```

3. **Access the App:**
   Open your web browser and navigate to the URL provided in the terminal (usually `http://localhost:8501`).

## Project Structure

```text
warsaw-padel-market-analyzer/
├── app.py                # Main Streamlit application
├── data_generator.py     # Script to generate mock competitor data
├── competitors.json      # Data file (generated)
├── requirements.txt      # Python dependencies
└── README.md             # Project documentation
```

## Dependencies

- [Streamlit](https://streamlit.io/) - Web app framework
- [Pandas](https://pandas.pydata.org/) - Data manipulation
- [Plotly](https://plotly.com/python/) - Interactive graphing
- [Folium](https://python-visualization.github.io/folium/) - Map visualization
- [Streamlit-Folium](https://github.com/randyzwitch/streamlit-folium) - Folium integration for Streamlit

## Deployment

This app is ready for deployment on **Streamlit Cloud**.
See [DEPLOYMENT.md](DEPLOYMENT.md) for a step-by-step guide.

## License

[MIT License](LICENSE)
