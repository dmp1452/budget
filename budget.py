import values

_cash = values.cash
_iaii_deposits = values.iaii_deposits
_roth_deposits = values.roth_deposits
_month = values.current_month
_year = values.current_year

months = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']

def get_income(month, year):
    if month in [0, 1, 2, 3]:
        season = 'spring'
    elif month in [4, 5, 6]:
        season = 'summer'
    else:              
        season = 'fall'
    
    income = f"{season}{year}_income"
    expenses = f'{season}{year}_expenses'
    return getattr(values, income, 0)- getattr(values,expenses,0)

        
def main_loop(count):
    global _cash, _iaii_deposits, _month, _roth_deposits, _year
    for i in range(count):
        _month = (_month+1)%12
        if _month == 0:
            _cash -= values.roth_recurring_deposit
            _roth_deposits += values.roth_recurring_deposit
            _year+=1
            print(f"{_year}-------")
        _cash *= (1 + values.cash_rate/12)
        _cash += get_income(_month, _year % 100)
        _cash -= values.iaii_recurring_deposit
        _iaii_deposits += values.iaii_recurring_deposit  
        
        print(f"{months[_month]}    cash: ${_cash:,.2f}  base iaii: ${_iaii_deposits:,.2f}    base roth: ${_roth_deposits:,.2f}")



if __name__ == "__main__":
    print("enter how many months ahead")
    count = input(">>")
    main_loop(int(count))