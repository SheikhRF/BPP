from flask import Flask, render_template, request, redirect, url_for, session, flash
import json
import os

app = Flask(__name__)
app.secret_key = 'supersecretkey'  # Change this!

# BankAccount class based on letsLearn.py
class BankAccount:
    def __init__(self, bank_data):
        self._balance = bank_data["balance"]
        self._pin = str(bank_data["pin"])
    
    def withdraw(self, amount):
        self._balance -= amount
        self.update_data()
        
    def deposit(self, amount):
        self._balance += amount
        self.update_data()
        
    def check_balance(self):
        return self._balance
    
    def change_pin(self, new_pin):
        self._pin = str(new_pin)
        self.update_data()
        
    def check_pin(self):
        return str(self._pin)
    
    def update_data(self):
        with open("bank_data.json", "w") as file:
            json.dump({"balance": self._balance, "pin": self._pin}, file, indent=4)

def get_user():
    with open("bank_data.json", "r") as file:
        bank_data = json.load(file)
    return BankAccount(bank_data)

@app.route('/', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        pin = request.form['pin']
        user = get_user()
        if pin == user.check_pin():
            session['logged_in'] = True
            return redirect(url_for('dashboard'))
        else:
            flash("Incorrect PIN. Please try again.", "danger")
    return render_template('login.html')

@app.route('/dashboard', methods=['GET', 'POST'])
def dashboard():
    if not session.get('logged_in'):
        return redirect(url_for('login'))
    user = get_user()
    message = ""
    if request.method == 'POST':
        action = request.form['action']
        if action == 'withdraw':
            amount = float(request.form['amount'])
            if amount > user.check_balance():
                message = "Insufficient funds."
            else:
                user.withdraw(amount)
                message = f"Withdrew {amount}. New balance is {user.check_balance()}"
        elif action == 'deposit':
            amount = float(request.form['amount'])
            user.deposit(amount)
            message = f"Deposited {amount}. New balance is {user.check_balance()}"
        elif action == 'change_pin':
            new_pin = request.form['new_pin']
            user.change_pin(new_pin)
            message = "PIN changed successfully."
        elif action == 'logout':
            session['logged_in'] = False
            return redirect(url_for('login'))
    return render_template('dashboard.html', balance=user.check_balance(), message=message)

if __name__ == '__main__':
    # Ensure bank_data.json exists
    if not os.path.exists("bank_data.json"):
        with open("bank_data.json", "w") as f:
            json.dump({"balance": 1000.0, "pin": "1234"}, f)
    app.run(debug=True)