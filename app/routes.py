from flask import render_template
from . import app

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/market-summary')
def market_summary():
    return render_template('market_summary.html')

@app.route('/economic-indicators')
def economic_indicators():
    return render_template('economic_indicators.html')

@app.route('/international-trade')
def international_trade():
    return render_template('international_trade.html')

@app.route('/investment-strategies')
def investment_strategies():
    return render_template('investment_strategies.html')
