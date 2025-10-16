from dash import Dash, html
import dash_bootstrap_components as dbc

app = Dash(__name__, external_stylesheets=[dbc.themes.BOOTSTRAP])

app.layout = dbc.Container(
    [
        dbc.Row(
            dbc.Col(
                html.H1("Welcome to the Dash Bootstrap App"),
                width={"size": 6, "offset": 3},
            )
        ),
        dbc.Row(
            dbc.Col(
                html.P("This is a simple Dash app using Bootstrap components."),
                width={"size": 6, "offset": 3},
            )
        ),
        dbc.Row(
            dbc.Col(
                dbc.Button("Click Me", color="primary"),
                width={"size": 6, "offset": 3},
            )
        ),
    ],
    fluid=True,
)

if __name__ == "__main__":
    app.run(debug=True)