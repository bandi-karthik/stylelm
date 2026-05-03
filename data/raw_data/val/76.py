### ---------------------- Question 1 ---------------------- ###
# TODO: Compute the result of the following expression. Store the result in the variable 'result'
# --- begin your code here --- #

expression_1 = (((1234*56+(7890)**0.5))/32-456) / (78+(987/65))
expression_2 = 4321
expression_3 = 0.45
expression_4 = (0.713)**3

result=expression_1 + expression_2 * expression_3 / expression_4

# --- end your code here --- #
print("%.4f" % result)  # print the result with 4 decimal places



### ---------------------- Question 2 ---------------------- ###
price_one_dozen = 2.99
price_seven_dozen = 18.99

# TODO: Compute the result of the 4 questions below. Store the result in the variables 'result_1', 'result_2', 'result_3', 'result_4' respectively.
# --- begin your code here --- #

def discount_percentage(actual_price,discount_price):
    return float((actual_price-discount_price)/actual_price)*100

# dozens_to_price : this converts the given number of dozens to it's price
# for all the 7 dozen boughts , price will be caliculated on 18.99, for not 7 dozen ones price will on original price.
def dozens_to_price(no_of_dozens):
    actual_price_of_7dozens = (7*price_one_dozen) #20.93
    dozens_applicable_for_discount = no_of_dozens - no_of_dozens % 7
    dozens_notapplicable_for_discount = no_of_dozens % 7
    return float((dozens_applicable_for_discount/7)*price_seven_dozen + dozens_notapplicable_for_discount*price_one_dozen)

# price_to_dozens : this converts the given amount to it's possible number of dozens
# first I have caliculated the total 7 dozens that can be made out of the price and for the remaining amount I have fitted them to the each dozen cost.
def price_to_dozens(total_price):
    number_of_7dozens = total_price//price_seven_dozen # we will not consider the decimal as they will not become the part of 7 dozen
    price_left_after_discounted_eggs = total_price - (price_seven_dozen)*number_of_7dozens
    non_discounted_dozens = price_left_after_discounted_eggs/price_one_dozen
    return int((number_of_7dozens*7) + non_discounted_dozens) # typecasted to int() as the output is required in integer format

# Functions testing
# for 22 dozens, the price using dozens_to_price is 59.96 : dozens_to_price(22)
# for 59.96 price, the dozens using price_to_dozen is 22 : price_to_dozen(59.96)
# both the ways the data is correct ((they imply the same)


# 1. What is the percentage discount when buying 7 dozens of eggs together?
no_of_dozens=7
result_1 = discount_percentage(no_of_dozens*price_one_dozen, dozens_to_price(no_of_dozens))

# 2. What is the maximum percentage discount you can get if you buy 11 dozens of eggs?
no_of_dozens=11
result_2 = discount_percentage(no_of_dozens*price_one_dozen, dozens_to_price(no_of_dozens))

# 3. What is the minimum cost to purchase 75,648,213 dozens of eggs?
no_of_dozens = 75648213
result_3 = dozens_to_price(no_of_dozens)

# 4. If you have $18,912,057.21, how many dozens of eggs can you buy at most?
cost=18912057.21
result_4 = price_to_dozens(cost)

# --- end your code here --- #
print("%.2f%%" % result_1)  # print the result in percentage with 2 decimal places
print("%.2f%%" % result_2)  # print the result in percentage with 2 decimal places
print("%.2f" % result_3)  # print the result with 2 decimal places
print(result_4)  # print the result, result_4 should be an integer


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
