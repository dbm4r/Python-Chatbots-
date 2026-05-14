# Shipping Cost Calculator with Functions, Style & Comments 🚚📦🚁

# Function to calculate ground shipping cost based on weight
def calculate_ground_shipping(weight):
    flat_charge = 20.00  # Flat fee for ground shipping
    if weight <= 2:
        return 1.50 * weight + flat_charge
    elif weight <= 6:
        return 3.00 * weight + flat_charge
    elif weight <= 10:
        return 4.00 * weight + flat_charge
    else:
        return 4.75 * weight + flat_charge

# Function for premium ground shipping (flat rate, weight doesn’t matter)
def calculate_premium_ground_shipping():
    return 125.00

# Function to calculate drone shipping cost based on weight
def calculate_drone_shipping(weight):
    if weight <= 2:
        return 4.50 * weight
    elif weight <= 6:
        return 9.00 * weight
    elif weight <= 10:
        return 12.00 * weight
    else:
        return 14.25 * weight

# Function to compare all methods and find the cheapest one
def find_cheapest_method(weight):
    # Calculate each cost using the appropriate function
    cost_ground = calculate_ground_shipping(weight)
    cost_premium = calculate_premium_ground_shipping()
    cost_drone = calculate_drone_shipping(weight)

    # Print all shipping cost options
    print(f"\n📦 Weight of package: {weight} lb")
    print(f"🚚 Ground shipping:       ${cost_ground:.2f}")
    print(f"💎 Premium ground:       ${cost_premium:.2f}")
    print(f"🚁 Drone shipping:        ${cost_drone:.2f}")

    # Find the lowest cost
    min_cost = min(cost_ground, cost_premium, cost_drone)

    # Determine which method was the cheapest
    if min_cost == cost_ground:
        method = "Ground Shipping 🚚"
    elif min_cost == cost_premium:
        method = "Premium Ground Shipping 💎"
    else:
        method = "Drone Shipping 🚁"

    # Display the cheapest option
    print(f"\n✅ Cheapest Option: {method} at ${min_cost:.2f}")

# ---------------------------
# MAIN EXECUTION BLOCK
# ---------------------------

# Set the weight of the package (replace with user input if needed)
# Example for testing
weight_input = 4.8

# Call the function to calculate and compare shipping costs
find_cheapest_method(weight_input)
