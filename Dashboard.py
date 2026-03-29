import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html

# =========================
# Load and prepare dataset
# =========================
FILE_PATH = "sales_dataset.xlsx"

def load_data(path: str) -> pd.DataFrame:
    df = pd.read_excel(path, engine="openpyxl")
    df.columns = df.columns.str.strip()
    
    # Convert text columns to string
    text_cols = ["product_name", "category", "customer_city", "gender"]
    for col in text_cols:
        df[col] = df[col].astype(str).str.strip()
    
    # Convert numeric columns
    numeric_cols = ["price", "quantity", "total_sales", "year", "month"]
    for col in numeric_cols:
        df[col] = pd.to_numeric(df[col], errors="coerce")
    
    # Convert order_date to datetime with day first
    df["order_date"] = pd.to_datetime(df["order_date"], errors="coerce", dayfirst=True)
    
    return df

# =========================
# KPI Calculations
# =========================
def create_kpis(df: pd.DataFrame):
    return {
        "🛒 Total Orders": df["order_id"].nunique(),
        "💰 Total Sales": f"${df['total_sales'].sum():,.2f}",
        "📦 Total Products": df["product_name"].nunique(),
        "👥 Avg Order Value": f"${round(df['total_sales'].mean(), 2)}",
    }

# =========================
# Create Charts
# =========================
def create_figures(df: pd.DataFrame):
    # Create Year-Month column for monthly trend
    df["year_month"] = df["order_date"].dt.to_period("M").dt.to_timestamp()

    # Monthly sales trend
    monthly_sales = df.groupby("year_month")["total_sales"].sum().reset_index()
    
    # Average sales per category
    category_sales = df.groupby("category")["total_sales"].mean().sort_values(ascending=False).reset_index()
    
    # Top products by sales
    top_products = df.groupby("product_name")["total_sales"].sum().sort_values(ascending=False).head(10).reset_index()
    
    # Orders by city
    city_orders = df.groupby("customer_city")["order_id"].count().sort_values(ascending=False).head(10).reset_index(name="Order_Count")
    
    # Line chart: Monthly sales trend
    fig_monthly = px.line(
        monthly_sales,
        x="year_month",
        y="total_sales",
        markers=True,
        title="📈 Monthly Sales Trend"
    )
    fig_monthly.update_xaxes(
        dtick="M1",
        tickformat="%b %Y",
        tickangle=45
    )
    
    # Bar chart: Average sales by category
    fig_category = px.bar(
        category_sales,
        x="category",
        y="total_sales",
        text="total_sales",
        title="🏷️ Average Sales by Category"
    )
    
    # Bar chart: Top 10 products by sales
    fig_top_products = px.bar(
        top_products,
        x="product_name",
        y="total_sales",
        text="total_sales",
        title="🔥 Top 10 Products by Sales"
    )
    
    # Pie chart: Orders by city
    fig_city = px.pie(
        city_orders,
        names="customer_city",
        values="Order_Count",
        title="🌍 Top Customer Cities"
    )
    
    return fig_monthly, fig_category, fig_top_products, fig_city

# =========================
# KPI Card Design
# =========================
def kpi_card(title, value):
    return html.Div(
        [
            html.H4(title, style={"marginBottom": "10px"}),
            html.H2(str(value), style={"margin": 0}),
        ],
        style={
            "backgroundColor": "#ffffff",
            "padding": "20px",
            "borderRadius": "16px",
            "boxShadow": "0 4px 12px rgba(0, 102, 204, 0.18)",
            "border": "2px solid #1e90ff",
            "width": "23%",
            "textAlign": "center",
        },
    )

# =========================
# Build App
# =========================
df = load_data(FILE_PATH)
kpis = create_kpis(df)
fig_monthly, fig_category, fig_top_products, fig_city = create_figures(df)

app = Dash(__name__)

app.layout = html.Div(
    style={
        "backgroundColor": "#dff6ff",
        "minHeight": "100vh",
        "padding": "24px",
        "fontFamily": "Trebuchet MS",
    },
    children=[
        html.H1(
            "📊 Sales Analytics Dashboard",
            style={
                "textAlign": "center",
                "marginBottom": "30px",
                "color": "#00509e"
            },
        ),

        dcc.Tabs(
            children=[
                # KPI Overview Tab
                dcc.Tab(
                    label="📊 Overview",
                    children=[
                        html.Div(
                            [kpi_card(title, value) for title, value in kpis.items()],
                            style={
                                "display": "flex",
                                "justifyContent": "space-between",
                                "flexWrap": "wrap",
                                "gap": "12px",
                                "margin": "30px",
                            },
                        )
                    ],
                ),

                # Monthly Sales Trend Tab
                dcc.Tab(
                    label="📈 Monthly Trend",
                    children=[dcc.Graph(figure=fig_monthly)]
                ),

                # Category Sales Tab
                dcc.Tab(
                    label="🏷️ Category Sales",
                    children=[dcc.Graph(figure=fig_category)]
                ),

                # Top Products Tab
                dcc.Tab(
                    label="🔥 Top Products",
                    children=[dcc.Graph(figure=fig_top_products)]
                ),

                # Customer Cities Tab
                dcc.Tab(
                    label="🌍 Customer Cities",
                    children=[dcc.Graph(figure=fig_city)]
                ),
            ]
        ),
    ],
)

# =========================
# Run App
# =========================
if __name__ == "__main__":
    app.run(debug=True)