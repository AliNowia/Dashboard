from dash import Dash, dcc, html
import plotly.express as px
import pandas as pd

"""
Assignment by: Ali Amr Salah
Data preprocessing, feature engineering and visualization
Page Styles were done by Ai
"""

df = pd.read_csv('modified.csv')
doa = pd.read_csv('doa_vs_all.csv')

app = Dash(__name__, title='Assignment: Predict no-show reasons')

GRAPH_STYLE = {
    'width': '45%',
    'display': 'inline-block',
    'padding': '10px',
    'boxSizing': 'border-box'
}

app.layout = html.Div(style={'fontFamily': 'Arial, sans-serif', 'padding': '20px'}, children=[
    html.H1('No Appointment Dataset Assignment', 
            style={'textAlign': 'center', 'marginBottom': '10px'}),
    html.H2('By: Ali Amr Salah', 
            style={'textAlign': 'center', 'marginBottom': '30px'}),
    
    html.Div([
        html.Div(style=GRAPH_STYLE, children=[
            dcc.Graph(
                figure=px.bar(doa, 'Day_Of_Appointment', 'Waiting_Time', color='No-show'),
                style={'height': '400px'}
            )
        ]),
        html.Div(style=GRAPH_STYLE, children=[
            dcc.Graph(
                figure=px.bar(doa, 'Day_Of_Appointment', 'SMS_received', color='No-show'),
                style={'height': '400px'}
            )
        ])
    ]),
    
    html.Div([
        html.Div(style=GRAPH_STYLE, children=[
            dcc.Graph(
                figure=px.bar(doa, 'Day_Of_Appointment', 'Diabetes', color='No-show'),
                style={'height': '400px'}
            )
        ]),
        html.Div(style=GRAPH_STYLE, children=[
            dcc.Graph(
                figure=px.bar(doa, 'Day_Of_Appointment', 'Scholarship', color='No-show'),
                style={'height': '400px'}
            )
        ])
    ]),
    
    html.Div([
        html.Div(style=GRAPH_STYLE, children=[
            dcc.Graph(
                figure=px.histogram(df, x='Age', y='Waiting_Time', color='Day_Of_Appointment', barmode='stack'),
                style={'height': '400px'}
            )
        ]),
        html.Div(style=GRAPH_STYLE, children=[
            dcc.Graph(
                figure=px.histogram(df, x='Age', y='No-show', color='Day_Of_Appointment', barmode='stack'),
                style={'height': '400px'}
            )
        ])
    ]),
    html.Div([
        html.H2('Notes:'),
        html.H3('1. We can see that on some days sms received are more than other days and also results in more people NOT showing up.'),
        html.H3('2. We can also see that people tend to show up more on Friday and Thursday than other days.'),
        html.H3('3. When comparing age with waiting time, we can see that as the age increases, people tend to wait less for appointments. (not sure)'),
        html.H3('4. When comparing age with not showing up, we can see that elder people tend to show up more than younger people. (not sure)')
    ])
])

if __name__ == '__main__':
    app.run(debug=True)