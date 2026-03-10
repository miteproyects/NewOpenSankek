# NewOpenSankey

Dual-country financial Sankey diagram visualization tool supporting both US Yahoo Finance data and Ecuadorian company financial data (NIIF-compliant).

## Features

- US Mode: Fetch live financial data from Yahoo Finance for any ticker symbol
- Ecuador Mode: View True Flavor S.A. and Supermaxi/Corp Favorita financial data
- Income statement Sankey flow visualization
- Multiple themes and color palettes
- KPI metrics with YoY comparison
- Export to HTML, PNG, SVG

## Running Locally

```bash
pip install -r requirements.txt
streamlit run sankey_app.py
```

## Data Sources

- US: Yahoo Finance (yfinance)
- Ecuador: Superintendencia de Companias - NIIF-compliant Financial Statements

## License

MIT
