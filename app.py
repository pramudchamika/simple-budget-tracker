"""
Web-based Budget Tracker using Flask
Run this file to start the web server and access the budget tracker via browser
"""

from flask import Flask, render_template, request, jsonify
from budget_calculator import BudgetTracker
import json

app = Flask(__name__)
tracker = BudgetTracker()

@app.route('/')
def home():
    """Render the main budget tracker page"""
    summary = tracker.get_summary()
    return render_template('index.html', summary=summary)

@app.route('/api/set_budget', methods=['POST'])
def set_budget():
    """API endpoint to set budget"""
    data = request.get_json()
    amount = data.get('amount', 0)
    result = tracker.set_budget(amount)
    return jsonify(result)

@app.route('/api/add_expense', methods=['POST'])
def add_expense():
    """API endpoint to add expense"""
    data = request.get_json()
    description = data.get('description', '').strip()
    amount = data.get('amount', 0)
    result = tracker.add_expense(description, amount)
    return jsonify(result)

@app.route('/api/remove_expense', methods=['POST'])
def remove_expense():
    """API endpoint to remove expense"""
    data = request.get_json()
    index = data.get('index', -1)
    result = tracker.remove_expense(index)
    return jsonify(result)

@app.route('/api/get_summary', methods=['GET'])
def get_summary():
    """API endpoint to get budget summary"""
    summary = tracker.get_summary()
    return jsonify(summary)

@app.route('/api/clear_all', methods=['POST'])
def clear_all():
    """API endpoint to clear all data"""
    result = tracker.clear_all()
    return jsonify(result)

if __name__ == '__main__':
    print("=" * 60)
    print("STARTING BUDGET TRACKER WEB APPLICATION")
    print("=" * 60)
    print("Open your web browser and go to: http://127.0.0.1:5000")
    print("Press Ctrl+C to stop the server")
    print("=" * 60)
    app.run(debug=True, host='127.0.0.1', port=5000)