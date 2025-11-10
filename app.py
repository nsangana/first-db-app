import os
import dash
import dash_bootstrap_components as dbc
from dash import html, dcc, Input, Output, State
from DatabricksChatbot import DatabricksChatbot
from model_serving_utils import is_endpoint_supported
from dotenv import load_dotenv

# Load environment variables from .env file for local development
load_dotenv()

# Ensure environment variable is set correctly
serving_endpoint = os.getenv('SERVING_ENDPOINT')
assert serving_endpoint, \
    ("Unable to determine serving endpoint to use for chatbot app. If developing locally, "
     "set the SERVING_ENDPOINT environment variable to the name of your serving endpoint. If "
     "deploying to a Databricks app, include a serving endpoint resource named "
     "'serving_endpoint' with CAN_QUERY permissions, as described in "
     "https://docs.databricks.com/aws/en/generative-ai/agent-framework/chat-app#deploy-the-databricks-app")

# Check if the endpoint is supported
endpoint_supported = is_endpoint_supported(serving_endpoint)

# Get dashboard URLs from environment variables
dashboard_urls = {
    'dashboard_1': os.getenv('DASHBOARD_1_URL'),
    'dashboard_2': os.getenv('DASHBOARD_2_URL'),
    'dashboard_3': os.getenv('DASHBOARD_3_URL'),
    'dashboard_4': os.getenv('DASHBOARD_4_URL'),
}

# Dashboard names (can be customized)
dashboard_names = {
    'dashboard_1': os.getenv('DASHBOARD_1_NAME', 'Analytics Dashboard'),
    'dashboard_2': os.getenv('DASHBOARD_2_NAME', 'Performance Metrics'),
    'dashboard_3': os.getenv('DASHBOARD_3_NAME', 'Insights'),
    'dashboard_4': os.getenv('DASHBOARD_4_NAME', 'Reports'),
}

def create_dashboard_iframe(dashboard_url, dashboard_name):
    """Create an iframe for embedding a Databricks dashboard."""
    if not dashboard_url:
        return dbc.Alert([
            html.H5(f"{dashboard_name} Not Configured", className="alert-heading mb-3"),
            html.P("This dashboard has not been configured yet.", className="mb-2"),
            html.Hr(),
            html.H6("Setup Instructions:", className="mb-2"),
            html.Ol([
                html.Li("Go to your Databricks workspace"),
                html.Li("Navigate to your dashboard"),
                html.Li("Click 'Share' → 'Embed'"),
                html.Li("Copy the embed URL"),
                html.Li("Add the URL to your app.yaml configuration"),
            ], className="mb-3"),
            html.P([
                "For more information, visit ",
                html.A(
                    "Databricks Dashboard Embedding Documentation",
                    href="https://docs.databricks.com/en/dashboards/index.html",
                    target="_blank",
                    className="alert-link"
                ),
                "."
            ], className="mb-0")
        ], color="info", className="mt-4")
    
    return html.Div([
        # Loading spinner
        dbc.Spinner(
            html.Div(id=f"loading-{dashboard_name.lower().replace(' ', '-')}", 
                    style={'height': '100px'}),
            color="primary",
            size="lg",
            spinner_style={"width": "3rem", "height": "3rem"}
        ),
        # Dashboard iframe
        html.Iframe(
            src=dashboard_url,
            style={
                'width': '100%',
                'height': 'calc(100vh - 200px)',
                'border': 'none',
                'borderRadius': '8px',
                'boxShadow': '0 2px 8px rgba(0,0,0,0.1)',
            },
            allow="fullscreen",
        ),
    ], className="dashboard-container")

def create_app_layout(chatbot=None):
    """Create the main app layout with tabs."""
    
    # Create tabs list
    tabs = [
        dbc.Tab(label="🤖 AI Assistant", tab_id="chatbot", 
               label_style={"fontWeight": "600"}),
    ]
    
    # Add dashboard tabs only if URLs are configured
    for key, url in dashboard_urls.items():
        if url:
            icon_map = {
                'dashboard_1': '📊',
                'dashboard_2': '📈',
                'dashboard_3': '💡',
                'dashboard_4': '📋',
            }
            tabs.append(
                dbc.Tab(
                    label=f"{icon_map.get(key, '📊')} {dashboard_names[key]}", 
                    tab_id=key,
                    label_style={"fontWeight": "600"}
                )
            )
    
    # Create tab content
    tab_content_items = [
        html.Div(
            chatbot.layout if chatbot else html.Div("Chatbot not available"),
            id="chatbot-content",
            style={'padding': '20px'}
        )
    ]
    
    for key, url in dashboard_urls.items():
        tab_content_items.append(
            html.Div(
                create_dashboard_iframe(url, dashboard_names[key]),
                id=f"{key}-content",
                style={'padding': '20px', 'display': 'none'}
            )
        )
    
    return html.Div([
        # Header
        dbc.Container([
            dbc.Row([
                dbc.Col([
                    html.H1("Ingredient Expert Intelligence Hub", 
                           className="text-center my-4",
                           style={
                               'fontWeight': '700',
                               'color': '#1B3139',
                               'fontSize': '2.5rem'
                           }),
                ], width=12)
            ])
        ], fluid=True),
        
        # Tabs navigation
        dbc.Container([
            dbc.Row([
                dbc.Col([
                    dbc.Tabs(
                        tabs,
                        id="navigation-tabs",
                        active_tab="chatbot",
                        className="mb-3"
                    ),
                ], width=12)
            ])
        ], fluid=True),
        
        # Tab content
        dbc.Container([
            html.Div(tab_content_items, id="tab-content-container")
        ], fluid=True, style={'height': 'calc(100vh - 200px)'}),
    ])

# Initialize the Dash app with a clean theme
app = dash.Dash(__name__, external_stylesheets=[dbc.themes.FLATLY], suppress_callback_exceptions=True)

# Inject custom CSS
app.index_string = '''
<!DOCTYPE html>
<html>
    <head>
        {%metas%}
        <title>{%title%}</title>
        {%favicon%}
        {%css%}
        <style>
            .nav-tabs .nav-link {
                color: #1B3139;
                border: 2px solid transparent;
                border-radius: 8px 8px 0 0;
                margin-right: 5px;
                transition: all 0.3s ease;
            }
            .nav-tabs .nav-link:hover {
                border-color: #FF3621;
                background-color: #F9F7F4;
            }
            .nav-tabs .nav-link.active {
                color: #FF3621;
                background-color: white;
                border-color: #FF3621 #FF3621 white;
                border-width: 2px;
            }
            .dashboard-container {
                background-color: white;
                border-radius: 8px;
                padding: 10px;
                box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            }
            @media (max-width: 768px) {
                .nav-tabs .nav-link {
                    font-size: 0.85rem;
                    padding: 0.5rem 0.75rem;
                }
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
'''

# Define the app layout based on endpoint support
if not endpoint_supported:
    app.layout = dbc.Container([
        dbc.Row([
            dbc.Col([
                html.H2('Welcome to your ingredient expert agent', className='mb-3'),
                dbc.Alert([
                    html.H5("Endpoint Type Not Supported", className="alert-heading mb-3"),
                    html.P(f"The endpoint '{serving_endpoint}' is not compatible with this basic chatbot template.", 
                           className="mb-2"),
                    html.P("This template only supports chat completions-compatible endpoints.", 
                           className="mb-3"),
                    html.Div([
                        html.P([
                            "For a richer chatbot template that supports all conversational endpoints on Databricks, ",
                            "please visit the ",
                            html.A("Databricks documentation", 
                                   href="https://docs.databricks.com/aws/en/generative-ai/agent-framework/chat-app",
                                   target="_blank",
                                   className="alert-link"),
                            "."
                        ], className="mb-0")
                    ])
                ], color="info", className="mt-4")
            ], width={'size': 8, 'offset': 2})
        ])
    ], fluid=True)
else:
    # Create the chatbot component
    chatbot = DatabricksChatbot(app=app, endpoint_name=serving_endpoint, height='calc(100vh - 250px)')
    
    # Set the layout with tabs
    app.layout = create_app_layout(chatbot)
    
    # Callback to handle tab switching
    @app.callback(
        [Output(f"{key}-content", "style") for key in ['chatbot'] + list(dashboard_urls.keys())],
        Input("navigation-tabs", "active_tab")
    )
    def switch_tab(active_tab):
        """Switch between tabs and show/hide content."""
        styles = []
        all_tabs = ['chatbot'] + list(dashboard_urls.keys())
        
        for tab_id in all_tabs:
            if tab_id == active_tab:
                styles.append({'padding': '20px', 'display': 'block'})
            else:
                styles.append({'padding': '20px', 'display': 'none'})
        
        return styles

if __name__ == '__main__':
    app.run(debug=True)
