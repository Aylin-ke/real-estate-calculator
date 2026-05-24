import streamlit as st

st.title("Rental Real Estate Calculator")
st.header("Input Data")

house_price = st.number_input("House Price", value=500000)
monthly_rent = st.number_input("Monthly Rent", value=3000)
down_payment = st.number_input("Down Payment", value=100000)
loan_term = st.number_input("Loan Term in Years", value=30)
annual_interest = st.number_input("Annual Interest", value=5.00)
monthly_taxes = st.number_input("Monthly Taxes", value=250)
st.markdown("---") # Draw a horizontal line to separate inputs and outputs
st.header("Output")

# 1. Calculate Down Payment Percentage
down_payment_pct = (down_payment / house_price) * 100

# 2. Calculate Principle (Loan Amount to borrow)
principle = house_price - down_payment

# Display the first three outputs on the dashboard
st.write(f"**House Price:** ${house_price:,.0f}")
st.write(f"**Down Payment ({down_payment_pct:.0f}%):** ${down_payment:,.0f}")
st.write(f"**Principle:** ${principle:,.0f}")
# 3. Calculate Monthly Mortgage Payment (Based on the provided formula)

# Step 1: Monthly interest rate
monthly_rate = (annual_interest / 100) / 12

# Handling the case where interest is 0 to avoid division by zero error
if monthly_rate == 0:
    monthly_mortgage = principle / (loan_term * 12)
else:
    # Step 2: Add 1 to the monthly rate
    rate_plus_one = 1 + monthly_rate
    
    # Step 3: Number of monthly payments
    num_payments = loan_term * 12
    
    # Step 4: Raise result to the negative power of number of payments
    power_result = rate_plus_one ** -num_payments
    
    # Step 5: Subtract result from 1
    one_minus_result = 1 - power_result
    
    # Step 6: Divide monthly rate by the result
    division_result = monthly_rate / one_minus_result
    
    # Step 7: Multiply by borrowed amount (Principle)
    monthly_mortgage = division_result * principle

# Display the Monthly Mortgage
st.write(f"**Monthly Mortgage:** ${monthly_mortgage:,.0f}")
# 4. Calculate Monthly Rent-to-Value ratio
rent_to_value = (monthly_rent / house_price) * 100

# 5. Calculate Annual Gross Rental
annual_gross_rental = monthly_rent * 12

# 6. Calculate Annual Profit
annual_profit = annual_gross_rental - ((monthly_mortgage + monthly_taxes) * 12)

# Display the final calculations
st.write(f"**Monthly Rent-To-Value:** {rent_to_value:.2f}%")
st.write(f"**Annual Gross Rental:** ${annual_gross_rental:,.0f}")
st.write(f"**Annual Profit:** ${annual_profit:,.0f}")