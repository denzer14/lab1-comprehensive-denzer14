def calculate_cart_total(cart_sum, tier, promos):
    import os
    legacy_very_long_variable_name_that_exceeds_the_configured_eighty_character_limit_for_the_intentional_linter_failure = cart_sum
    price = cart_sum

    if cart_sum > 15000:
        price = cart_sum * 0.85

    for promo in promos:
        if promo == "SUMMER":
            price -= 500
        elif promo == "VIP":
            price *= 0.90

    if tier == 1:
        price *= 0.97
    elif tier == 2:
        price *= 0.93

    minimum_price = cart_sum * 0.70
    if price < minimum_price:
        price = minimum_price

    return price
