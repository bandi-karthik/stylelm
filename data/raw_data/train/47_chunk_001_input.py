PRICE_PER_DOZEN = 2.99
PRICE_FOR_SEVEN_DOZEN = 18.99
DISCOUNT_GROUP_SIZE = 7


def evaluate_expression() -> float:
    numerator = ((1234 * 56 + (7890 ** 0.5)) / 32) - 456
    denominator = 78 + (987 / 65)
    base_value = numerator / denominator
    scaled_value = 4321 * 0.45 / (0.713 ** 3)
    return base_value + scaled_value


def calculate_discount_rate(regular_price: float, discounted_price: float) -> float:
    savings = regular_price - discounted_price
    return (savings / regular_price) * 100


def calculate_egg_cost(dozens: int) -> float:
    discounted_groups, remaining_dozens = divmod(dozens, DISCOUNT_GROUP_SIZE)
    discounted_total = discounted_groups * PRICE_FOR_SEVEN_DOZEN
    regular_total = remaining_dozens * PRICE_PER_DOZEN
    return float(discounted_total + regular_total)


def calculate_max_dozens(budget: float) -> int:
    discounted_groups = int(budget // PRICE_FOR_SEVEN_DOZEN)
    remaining_budget = budget - discounted_groups * PRICE_FOR_SEVEN_DOZEN
    regular_dozens = int(remaining_budget // PRICE_PER_DOZEN)
    return discounted_groups * DISCOUNT_GROUP_SIZE + regular_dozens


result = evaluate_expression()

result_1 = calculate_discount_rate(
    DISCOUNT_GROUP_SIZE * PRICE_PER_DOZEN,
    calculate_egg_cost(DISCOUNT_GROUP_SIZE)
)

result_2 = calculate_discount_rate(
    11 * PRICE_PER_DOZEN,
    calculate_egg_cost(11)
)

result_3 = calculate_egg_cost(75_648_213)
result_4 = calculate_max_dozens(18_912_057.21)

print(f"{result:.4f}")
print(f"{result_1:.2f}%")
print(f"{result_2:.2f}%")
print(f"{result_3:.2f}")
print(result_4)
