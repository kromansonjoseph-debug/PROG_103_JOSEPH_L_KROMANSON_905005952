# --- INITIAL SETTINGS ---
total_revenue = 0.0
total_profit = 0.0
total_loss = 0.0

while True:
    print("      Small Business Calculator System          ")

    #INPUT SECTION
    item = input("Enter product name: ")
    cost = float(input("Cost price for one " + item + ": "))
    sell = float(input("Selling price for one " + item + ": "))
    qty = int(input("Quantity sold: "))

    #FORMULAS
    item_revenue = sell * qty
    item_cost = cost * qty
    current_item_profit = item_revenue - item_cost

    #DISPLAY RESULTS (Showing both Profit and Loss)
    print("\nSummary for: " + item)
    print("Total Revenue: Le " + str(item_revenue))

    if current_item_profit < 0:
        #If it's a loss, show the loss amount and 0 for profit
        print("NET LOSS: Le " + str(abs(current_item_profit)))
        print("NET PROFIT: Le 0")
        total_loss = total_loss + abs(current_item_profit)
    else:
        # If it's a profit, show the profit amount and 0 for loss
        print("NET LOSS: Le 0")
        print("NET PROFIT: Le " + str(current_item_profit))
        total_profit = total_profit + current_item_profit

    #Update total revenue regardless
    total_revenue = total_revenue + item_revenue

    # 4. LOOP CONTROL (Exit logic for 1st good or any subsequent good)
    print("------------------------------------------")
    repeat = input("Do you have another good to enter? (yes/no): ")

    if repeat.lower() == "no":
        # The "Nice Message" triggers as soon as they say no
        print("\nThank you for using the system! We hope your business prospers today.")
        break

# 5. FINAL REPORT
print("       FINAL DAILY BUSINESS REPORT        ")
print("GRAND TOTAL REVENUE: Le " + str(total_revenue))

print("TOTAL NET PROFIT:    Le " + str(total_profit))
print("TOTAL NET LOSSES:    Le " + str(total_loss))


