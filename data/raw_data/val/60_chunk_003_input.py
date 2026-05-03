def build_final_cart(picked_counts, returned_counts, pending_counts, class_names):
    final_cart = {}

    for class_id, count in picked_counts.items():
        product_name = class_names[class_id]
        final_cart[product_name] = final_cart.get(product_name, 0) + count
        print(f"Picked {count}-{product_name}")

    if returned_counts:
        print()
        for class_id, count in returned_counts.items():
            product_name = class_names[class_id]
            final_cart[product_name] = final_cart.get(product_name, 0) - count
            print(f"Returned {count}-{product_name}")

    print()
    for class_id, count in pending_counts.items():
        if count > 0:
            print(f"CartValue is {count}-{class_names[class_id]}")
        else:
            print("Nothing Bought, Cart is Empty")

    return final_cart


if __name__ == "__main__":
    model, class_names, class_lookup = load_detector(MODEL_PATH)
    required_ids = get_required_class_ids(class_lookup)
    picked, returned, pending = run_cart_tracking("E:/Projects/shop/live_check/vid_1.mp4", model, required_ids)
    final_cart = build_final_cart(picked, returned, pending, class_names)
