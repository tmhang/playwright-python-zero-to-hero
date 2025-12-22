# Day 001 — Operators practice (isolate failures)

def run_case(username: str, password: str, status_code: int, items_in_cart: int) -> None:
    username = username.strip()

    is_username_ok = (username != "")
    is_password_ok = (len(password) >= 6)
    is_status_ok = (status_code == 200)
    is_cart_ok = (items_in_cart > 0)

    print("is_password_ok:", is_password_ok)
    print("is_username_ok:", is_username_ok)

    login_ok = is_username_ok and is_password_ok
    if login_ok:
        print("Login successful")
    else:
        if not is_username_ok:
            print("Login failed: Username cannot be empty.")
        if not is_password_ok:
            print("Login failed: Password must be at least 6 characters long.")

    print("is_status_ok:", is_status_ok)
    print("is_cart_ok:", is_cart_ok)

    checkout_ok = is_status_ok and is_cart_ok
    if checkout_ok:
        print("Checkout successful")
    else:
        if not is_status_ok:
            print("Checkout failed: Status code is not 200.")
        if not is_cart_ok:
            print("Checkout failed: No items in cart.")


if __name__ == "__main__":
    print("Baseline:")
    run_case("Hang ", "abc123", 200, 2)
    print("\nRun 1 (fail password):")
    run_case("Hang ", "123", 200, 2)
    print("\nRun 2 (fail username):")
    run_case("   ", "abc123", 200, 2)
    print("\nRun 3 (fail status):")
    run_case("Hang ", "abc123", 500, 2)
    print("\nRun 4 (fail cart):")
    run_case("Hang ", "abc123", 200, 0)
