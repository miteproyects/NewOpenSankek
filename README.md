# NewOpenSankey 🔗

Interactive Financial Sankey Diagram Generator built with Streamlit + Plotly.

## Features
- **Data Input**: Load examples (finance/energy), upload JSON/CSV, or manual entry.
- **Live Editor**: Tabs for nodes/links with data_editor—add/edit/delete in real-time.
- **Preview**: Drag/zoom Plotly Sankey with hover details, custom colors/groups.
- **Customizations**: Light/dark theme, node colors/labels.
- **Exports**: PNG/SVG (Kaleido), HTML embed, JSON data.
- **Responsive**: Wide layout, session-persistent changes.

## Quick Start
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Data Format (JSON)
```json
{
  \"nodes\": [{\"label\": \"Revenue\", \"color\": \"#90EE90\", \"group\": \"Income\"}],
  \"links\": [{\"source\": \"Revenue\", \"target\": \"Expenses\", \"value\": 100}]
}
```

## Examples
- `examples/finance.json`: Revenue → Costs → Profit flows.
- `examples/energy.json`: Sources → Consumption.

## Dependencies
See `requirements.txt`. Kaleido for static exports (works on Mac/Windows/Linux).

## Customization
Edit `.streamlit/config.toml` for themes. Add more examples or extend app.py.

Pro-level tool for finance viz—budgets, P&L, investments. Enjoy! 🦞