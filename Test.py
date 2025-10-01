def get_yearly_revenue(monthly_revenue):
    """월간 매출을 받아서 연간 매출을 반환"""
    return monthly_revenue * 12

def get_yearly_expenses(monthly_expenses):
    """월간 비용을 받아서 연간 비용을 반환"""
    return monthly_expenses * 12

def get_tax_amount(profit):
    """이익을 받아서 세금 금액을 반환 (if/else 사용)"""
    if profit > 100000:
        tax_rate = 0.25  # 25% 세율
    else:
        tax_rate = 0.15  # 15% 세율
    
    return profit * tax_rate

def apply_tax_credits(tax_amount, tax_credits):
    """세금 금액과 세액 공제율을 받아서 할인할 금액을 반환"""
    return tax_amount * tax_credits

# /YOUR CODE

# BLUEPRINT | DONT EDIT

monthly_revenue = 5500000
monthly_expenses = 2700000
tax_credits = 0.01

yearly_revenue = get_yearly_revenue(monthly_revenue)
yearly_expenses = get_yearly_expenses(monthly_expenses)

profit = yearly_revenue - yearly_expenses

tax_amount = get_tax_amount(profit)

final_tax_amount = tax_amount - apply_tax_credits(tax_amount, tax_credits)

print(f"Your tax bill is: ${final_tax_amount}")
