import dash
from dash import html, dcc
import plotly.express as px
import pandas as pd
import webbrowser

# ---------------------------------------------------------------
# Load Dataset
# ---------------------------------------------------------------
df = px.data.gapminder()
df_latest = df[df["year"] == df["year"].max()]

# ---------------------------------------------------------------
# Initialize Dash
# ---------------------------------------------------------------
app = dash.Dash(__name__)

# ---------------------------------------------------------------
# Inject CSS properly
# ---------------------------------------------------------------
app.index_string = """
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>TripTrends Dashboard</title>
        {%favicon%}
        {%css%}

        <style>
            body {
                background: linear-gradient(135deg, #e0f7ff, #f3e8ff);
                background-attachment: fixed;
                margin: 0;
                padding: 0;
                font-family: Arial;
            }
            .main-container {
                background: rgba(255, 255, 255, 0.55);
                padding: 25px;
                border-radius: 20px;
                margin: 25px;
                backdrop-filter: blur(8px);
            }
            h1 {
                text-align: center;
                color: #003366;
            }
        </style>
    </head>

    <body>
        {%app_entry%}
        <footer>
            {%config%}
            {%scripts%}
            {%renderer%}
        </footer>
    </body>
</html>
"""

# ---------------------------------------------------------------
# Prepare Bubble Chart (WITH LABELS)
# ---------------------------------------------------------------
bubble_fig = px.scatter(
    df_latest, x="pop", y="gdpPercap",
    size="lifeExp", color="continent",
    hover_name="country", size_max=50,
    title="🟡 Population vs GDP Per Capita (Bubble Chart)"
)

countries_to_label = ["India", "United States"]

for country in countries_to_label:
    row = df_latest[df_latest["country"] == country].iloc[0]
    
    label_text = (
        f"{country}<br>"
        f"Pop: {row['pop']:,}<br>"
        f"GDP: {row['gdpPercap']:.2f}"
    )

    bubble_fig.add_annotation(
        x=row["pop"],
        y=row["gdpPercap"],
        text=label_text,
        showarrow=True,
        arrowhead=2,
        arrowcolor="black",
        font=dict(size=12, color="black"),
        bgcolor="rgba(255,255,255,0.9)",
        bordercolor="black",
        borderwidth=1
    )

bubble_fig.update_layout(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(255,255,255,0.5)",
    title_font=dict(size=24, color="#003366")
)

# ---------------------------------------------------------------
# Layout
# ---------------------------------------------------------------
app.layout = html.Div(
    html.Div(
        className="main-container",
        children=[

            html.H1("🌍 TripTrends Global Dashboard"),
            html.Br(),

            # 1 - Map
            dcc.Graph(
                figure=px.choropleth(
                    df_latest, locations="iso_alpha", color="lifeExp",
                    hover_name="country", color_continuous_scale="Viridis",
                    title="🌎 Global Life Expectancy Overview"
                ).update_layout(
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(255,255,255,0.5)",
                    title_font=dict(size=24, color="#003366")
                )
            ),
            html.Br(),

            # 2 - Bar
            dcc.Graph(
                figure=px.bar(
                    df_latest.nlargest(10, "gdpPercap"),
                    x="country", y="gdpPercap", color="continent", text_auto=".2s",
                    title="💰 Top 10 Countries by GDP Per Capita"
                ).update_layout(
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(255,255,255,0.5)",
                    title_font=dict(size=24, color="#003366")
                )
            ),
            html.Br(),

            # 3 - Line
            dcc.Graph(
                figure=px.line(
                    df[df["country"].isin(["India", "United States", "China", "Japan", "Germany"])],
                    x="year", y="gdpPercap", color="country", markers=True,
                    title="📈 GDP Per Capita Trends (1952–2007)"
                ).update_layout(
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(255,255,255,0.5)",
                    title_font=dict(size=24, color="#003366")
                )
            ),
            html.Br(),

            # 4 - Pie
            dcc.Graph(
                figure=px.pie(
                    df_latest, names="continent", values="pop", color="continent", hole=0.3,
                    title="🌐 Population Share by Continent"
                ).update_traces(textinfo="percent+label").update_layout(
                    paper_bgcolor="rgba(0,0,0,0)",
                    title_font=dict(size=24, color="#003366")
                )
            ),
            html.Br(),

            # 5 - Scatter
            dcc.Graph(
                figure=px.scatter(
                    df_latest, x="gdpPercap", y="lifeExp",
                    color="continent", size="pop", hover_name="country",
                    title="📉 Relationship: GDP vs Life Expectancy"
                ).update_layout(
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(255,255,255,0.5)",
                    title_font=dict(size=24, color="#003366")
                )
            ),
            html.Br(),

            # 6 - Bubble (with labels)
            dcc.Graph(figure=bubble_fig),
            html.Br(),

            # 7 - Box
            dcc.Graph(
                figure=px.box(
                    df_latest, x="continent", y="lifeExp", color="continent",
                    title="🔍 Life Expectancy Spread by Continent"
                ).update_layout(
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(255,255,255,0.5)",
                    title_font=dict(size=24, color="#003366")
                )
            ),
            html.Br(),

            # 8 - Area
            dcc.Graph(
                figure=px.area(
                    df.groupby("year")["pop"].sum().reset_index(),
                    x="year", y="pop",
                    title="📊 Global Population Growth (1952–2007)"
                ).update_layout(
                    paper_bgcolor="rgba(0,0,0,0)",
                    plot_bgcolor="rgba(255,255,255,0.5)",
                    title_font=dict(size=24, color="#003366")
                )
            ),
            html.Br(),

            html.Div(
                "Created by TripTrends Team ✈️",
                style={"textAlign": "center", "color": "#333", "fontSize": "16px"}
            )
        ]
    )
)

# ---------------------------------------------------------------
# Run App
# ---------------------------------------------------------------
if __name__ == "__main__":
    webbrowser.open("http://127.0.0.1:8050/")
    app.run(debug=True)
