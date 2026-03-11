def product_revenue(data):
    product_revenue = {}
    for order in data:
        if order["status"] =="Delivered":
             product = order("product")
             revenue = order["price"] * order["quantity"]

             if product in product_revenue:
                product_revenue[product] += revenue
             else:
                product_revenue[product] = revenue
    print("product_revenue")           
    print(product_revenue)

