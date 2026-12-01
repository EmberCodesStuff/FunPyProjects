# im super proud of this!

f_stock = {"Banana": 10,
           "Apple": 15,
            "Orange": 32,
            "Pear": 15}

f_rate = {"Banana": 20,
           "Apple": 80,
           "Orange": 60,
           "Pear": 90}

u_f_qty = {}

for i in f_stock.keys():
    qty = int(input(f"Enter the quantity of {i}s you want to buy: "))
    if qty <= f_stock[i]:
        u_f_qty[i] = qty
    else:
        print(f"Sorry, but we only have {f_stock[i]} {i}s in stock. But you may get {f_stock[i]} {i}s.")
        u_f_qty[i] = f_stock[i]
    print()    
    
def GenerateShopkeeprReport():
    print("Shopkeeper's Report:")
    print("Items sold today:")
    for i in u_f_qty:
        if u_f_qty[i] > 0:
            print(f"{i}s: {u_f_qty[i]}")
            f_stock[i] -= u_f_qty[i]
            print(f"Remaining {i}s in stock: {f_stock[i]}")     

GenerateShopkeeprReport()   

def GenerateUserBill():
    total = 0 
    print("Your Bill: ")
    for i in u_f_qty:
        if u_f_qty[i] > 0:
            item_total = u_f_qty[i] * f_rate[i]
            total += item_total
            print(f"{i}s: {u_f_qty[i]} x {f_rate[i]} = {item_total}") 
    print(f"Total Amount to be paid: {total}\nPlease pay the sum at the counter.")
        
GenerateUserBill()
