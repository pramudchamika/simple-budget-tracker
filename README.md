# Simple Budget Tracker

A modern web-based budget tracking application built with Python Flask. Track your monthly expenses and get warnings when your balance gets low.

## Features

- 🏦 Set monthly budget in Sri Lankan Rupees (LKR)
- 💰 Add and track expenses with descriptions
- ⚠️ Low funds warning when balance drops below 500 LKR
- 🗑️ Remove individual expenses
- 📊 Real-time budget summary with visual cards
- 🌐 Modern, responsive web interface
- 📱 Mobile-friendly design

## Installation & Setup

### Prerequisites
- Python 3.7 or higher
- pip (Python package installer)

### Quick Start

1. **Clone or download the project files**

2. **Install dependencies:**
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the application:**
   ```bash
   python app.py
   ```

4. **Open your web browser and go to:**
   ```
   http://127.0.0.1:5000
   ```

## Usage

1. **Set Your Budget**: Enter your monthly budget amount in LKR
2. **Add Expenses**: Enter expense descriptions and amounts
3. **Monitor Balance**: Watch your remaining balance in real-time
4. **Low Funds Alert**: Get warned when balance drops below 500 LKR
5. **Manage Expenses**: Remove expenses if needed or clear all data

## File Structure

```
simple-budget-tracker/
├── app.py                 # Flask web application
├── budget_calculator.py   # Core budget logic
├── requirements.txt       # Python dependencies
├── templates/
│   └── index.html        # Main web interface
└── README.md             # This file
```

## API Endpoints

- `GET /` - Main web interface
- `POST /api/set_budget` - Set monthly budget
- `POST /api/add_expense` - Add new expense
- `POST /api/remove_expense` - Remove expense by index
- `GET /api/get_summary` - Get budget summary
- `POST /api/clear_all` - Clear all data

## Technologies Used

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3, JavaScript (Vanilla)
- **Icons**: Font Awesome
- **Styling**: Custom CSS with gradients and animations

## Features in Detail

### Budget Management
- Set monthly budget with validation
- Automatic expense tracking
- Real-time balance calculation

### Expense Tracking
- Add expenses with descriptions
- View expense history
- Remove unwanted expenses
- Clear all data option

### User Interface
- Modern, responsive design
- Mobile-friendly layout
- Visual feedback with colors and icons
- Smooth animations and transitions

### Safety Features
- Input validation
- Error handling
- Confirmation dialogs for destructive actions
- Low funds warnings

## Troubleshooting

### Port Already in Use
If you get an error about port 5000 being in use:
```bash
# Find process using port 5000
netstat -ano | findstr :5000

# Kill the process (replace XXXX with actual PID)
taskkill /PID XXXX /F
```

### Missing Dependencies
If Flask is not installed:
```bash
pip install flask
```

### Browser Issues
- Make sure you're using a modern web browser
- Clear browser cache if interface doesn't load properly
- Try refreshing the page

## Contributing

Feel free to fork this project and add new features!

## License

This project is open source and available under the MIT License.