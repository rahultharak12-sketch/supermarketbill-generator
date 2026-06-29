from datetime import datetime

name = input("Enter your name: ")

lists = '''
Rice  Rs 20/kg
Sugar Rs 30/kg
Salt  Rs 20/kg
Oil   Rs 80/liter
Lays  Rs 10/packet
Maggi Rs 30/kg
'''

items = {
    'rice': 20,
    'sugar': 30,
    'salt': 20,
    'oil': 80,
    'lays': 10,
    'maggi': 30
}

price = 0
pricelist = []
totalprice = 0
finalamount = 0
ilist = []
qlist = []
plist = []

option = int(input("For list of items press 1: "))
if option == 1:
    print(lists)

for i in range(len(items)):
    inp1 = int(input("If you want to buy press 1 or 2 to exit: "))
    if inp1 == 2:
        break
    elif inp1 == 1:
        item = input("Enter your item: ").lower()
        quantity = int(input("Enter quantity: "))
        if item in items:
            price = quantity * items[item]
            pricelist.append((item, quantity, items[item], price))
            totalprice += price
            ilist.append(item)
            qlist.append(quantity)
            plist.append(price)
        else:
            print("Sorry, item is not available.")
    else:
        print("You entered a wrong number.")

gst = (totalprice * 5) / 100
finalamount = totalprice + gst

inp = input("Can I bill the items? (yes or no): ")
if inp.lower() == 'yes':
    if finalamount != 0:
        print("\n====== BILL ======")
        print("Name:", name)
        print("Date:", datetime.now())
        print("------------------")
        print("S.No  Item   Qty   Price")
        for i in range(len(pricelist)):
            print(f"{i+1:<5} {ilist[i]:<6} {qlist[i]:<5} {plist[i]:<6}")
        print("------------------")
        print(f"Total: Rs {totalprice}")
        print(f"GST (5%): Rs {gst}")
        print(f"Final Amount: Rs {finalamount}")
        print("==================")
else:
    print("Thank you! Visit again.")





