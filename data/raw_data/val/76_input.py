expression_1 = ((1234 * 56 + 7890 ** 0.5) / 32 - 456) / (78 + 987 / 65)
expression_2 = 4321
expression_3 = 0.45
expression_4 = 0.713 ** 3
result = expression_1 + expression_2 * expression_3 / expression_4
print('%.4f' % result)
price_one_dozen = 2.99
price_seven_dozen = 18.99

def discount_percentage(actual_price, discount_price):
    return float((actual_price - discount_price) / actual_price) * 100

def dozens_to_price(no_of_dozens):
    actual_price_of_7dozens = 7 * price_one_dozen
    dozens_applicable_for_discount = no_of_dozens - no_of_dozens % 7
    dozens_notapplicable_for_discount = no_of_dozens % 7
    return float(dozens_applicable_for_discount / 7 * price_seven_dozen + dozens_notapplicable_for_discount * price_one_dozen)

def price_to_dozens(total_price):
    number_of_7dozens = total_price // price_seven_dozen
    price_left_after_discounted_eggs = total_price - price_seven_dozen * number_of_7dozens
    non_discounted_dozens = price_left_after_discounted_eggs / price_one_dozen
    return int(number_of_7dozens * 7 + non_discounted_dozens)
no_of_dozens = 7
result_1 = discount_percentage(no_of_dozens * price_one_dozen, dozens_to_price(no_of_dozens))
no_of_dozens = 11
result_2 = discount_percentage(no_of_dozens * price_one_dozen, dozens_to_price(no_of_dozens))
no_of_dozens = 75648213
result_3 = dozens_to_price(no_of_dozens)
cost = 18912057.21
result_4 = price_to_dozens(cost)
print('%.2f%%' % result_1)
print('%.2f%%' % result_2)
print('%.2f' % result_3)
print(result_4)

def jonny_daily_pay(high_temp, base_rate, hours_worked):
    if high_temp > 70:
        standard_temp = 70
        increase_in_base_rate = (high_temp - standard_temp) // 10 * 10
        current_pay_base_rate = base_rate + increase_in_base_rate / 100 * base_rate
        total_pay = hours_worked * current_pay_base_rate
        return total_pay
    else:
        return hours_worked * base_rate
