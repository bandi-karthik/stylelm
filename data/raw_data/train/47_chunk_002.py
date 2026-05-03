### ---------------------- Question 3 ---------------------- ###
def jonny_daily_pay(high_temp, base_rate, hours_worked):
    # TODO: Implement the function to calculate Jonny's daily pay based on the temperature and hours worked
    # --- begin your code here (delete 'pass' before starting) --- #
    if high_temp>70:
        standard_temp = 70
        increase_in_base_rate = ((high_temp-standard_temp)//10)*10 # percentage , 
        # //10 is used to exclude cases like high_temp increase of 16, 15 etc (which are not rounding to next 10)
        current_pay_base_rate = base_rate + (increase_in_base_rate/100)*base_rate # adding extra base_rate 
        total_pay = (hours_worked*current_pay_base_rate)
        return total_pay
    else:
        # if high_temperature is less than or equal to 70 , we will pay at base base_rate
        return hours_worked*base_rate

# Function test
# jonny_daily_pay(90,50,2))
#jonny_daily_pay(83.21,18.44, 11.79)
# jonny_daily_pay(50,40,8)
    # --- end your code here --- #
