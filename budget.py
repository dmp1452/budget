from values import *

_cash = cash
_iaii_deposits = iaii_deposits
_roth_deposits = roth_deposits
_month = current_month
_year = current_year

##hash the income
months = ['jan', 'feb', 'mar', 'apr', 'may', 'jun', 'jul', 'aug', 'sep', 'oct', 'nov', 'dec']


def main_loop(count):
    global _cash, _iaii_deposits, _month, _roth_deposits, _year
    for i in range(count):
        _month = (_month+1)%12
        _cash *= (1+cash_rate/12)
        _cash -= iaii_recurring_deposit
        _iaii_deposits+=iaii_recurring_deposit

        if _month == 1:
            _cash -= roth_recurring_deposit
            _roth_deposits+=roth_recurring_deposit
            _year+=1
            print(_year)
        
        print(f"{months[_month]}    cash: ${_cash:,.2f}  base iaii: ${_iaii_deposits:,.2f}    base roth: ${_roth_deposits:,.2f}")



if __name__ == "__main__":
    print("enter how many months ahead")
    count = input(">>")
    main_loop(int(count))