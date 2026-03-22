# Retail Store Management System

script_dir = os.path.dirname(os.path.abspath(__file__))

# ---------------------------
# TASK 1: READ FILE
# ---------------------------
def read_file():
    data = []
    try:
        with open("c:/Users/hassa/Desktop/assingemt .gcis/sales_data.csv", "r") as file:
            for line in file:
                parts = line.strip().split(",")

                name = parts[0].strip()
                product = parts[1].strip()
                quantity = int(parts[2])
                price = int(parts[3])

                data.append([name, product, quantity, price])

    except FileNotFoundError:
        print("File not found!")

    return data


# ---------------------------
# VIEW ALL RECORDS
# ---------------------------
def view_records(data):
    print("------ SALES RECORDS ------")
    print("Customer   Product     Quantity   Price   Total")
    print("------------------------------------------------")

    for record in data:
        name = record[0]
        product = record[1]
        quantity = record[2]
        price = record[3]
        total = quantity * price

        print(f"{name:<10} {product:<10} {quantity:<10} {price:<7} {total}")


# ---------------------------
# TASK 2: SALES SUMMARY
# ---------------------------
def sales_summary(data):
    total_revenue = 0
    total_quantity = 0

    for record in data:
        quantity = record[2]
        price = record[3]

        total = quantity * price

        total_revenue += total
        total_quantity += quantity

    if len(data) > 0:
        average = total_revenue / len(data)
    else:
        average = 0

    print("Total Revenue:", total_revenue)
    print("Total Quantity Sold:", total_quantity)
    print("Average Sale Amount:", average)


# ---------------------------
# TASK 3: PRODUCT SEARCH
# ---------------------------
def search_product(data):
    search = input("Enter Product Name to Search: ").lower()

    found = False
    total_sales = 0

    print("Customer   Quantity   Price   Total")
    print("--------------------------------------")

    for record in data:
        product = record[1].lower()

        if product == search:
            found = True

            name = record[0]
            quantity = record[2]
            price = record[3]
            total = quantity * price

            total_sales += total

            print(f"{name:<10} {quantity:<10} {price:<7} {total}")

    if found:
        print("Total Sales for", search, ":", total_sales)
    else:
        print("Product not found in records.")


# ---------------------------
# TASK 4: CUSTOMER ANALYSIS
# ---------------------------
def customer_analysis(data):
    customer_totals = {}

    for record in data:
        name = record[0]
        total = record[2] * record[3]

        if name in customer_totals:
            customer_totals[name] += total
        else:
            customer_totals[name] = total

    max_customer = ""
    max_amount = 0

    for name in customer_totals:
        if customer_totals[name] > max_amount:
            max_amount = customer_totals[name]
            max_customer = name

    print("Highest Spending Customer:", max_customer)
    print("Amount Spent:", max_amount)


# ---------------------------
# TASK 5 menu: 
# ---------------------------
def save_summary(data):
    total_revenue = 0
    product_count = {}

    for record in data:
        total_revenue += record[2] * record[3]

        product = record[1]

        if product in product_count:
            product_count[product] += record[2]
        else:
            product_count[product] = record[2]

    # find most sold product
    most_product = ""
    max_qty = 0

    for p in product_count:
        if product_count[p] > max_qty:
            max_qty = product_count[p]
            most_product = p

    # find highest customer
    customer_totals = {}
    for record in data:
        name = record[0]
        total = record[2] * record[3]

        if name in customer_totals:
            customer_totals[name] += total
        else:
            customer_totals[name] = total

    max_customer = max(customer_totals, key=customer_totals.get)

    script_dir = os.path.dirname(os.path.abspath(__file__))
    # write to file
    with open("sales_summary.txt", "w") as file:
        file.write("Total Revenue: " + str(total_revenue) + "\n")
        file.write("Highest Spending Customer: " + max_customer + "\n")
        file.write("Most Sold Product: " + most_product + "\n")

    print("Summary saved to sales_summary.txt")


# ---------------------------
# TASK 6: summary
# ---------------------------
def menu():
    data = read_file()

    while True:
        print("\n------ MENU ------")
        print("1. View All Records")
        print("2. View Sales Summary")
        print("3. Search Product")
        print("4. Customer Analysis")
        print("5. Save Summary to File")
        print("6. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            view_records(data)

        elif choice == "2":
            sales_summary(data)

        elif choice == "3":
            search_product(data)

        elif choice == "4":
            customer_analysis(data)

        elif choice == "5":
            save_summary(data)

        elif choice == "6":
            print("Exiting Program...")
            break

        else:
            print("Invalid choice! Try again.")


# ---------------------------
# RUN PROGRAM
# ---------------------------
menu()