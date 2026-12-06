# Camryn Graham 
# 12/5/25
# I did not help anyone with this project, I did not receive help from anyone for this project and I did not use the internet in ANY way for this project
import os

SUNDAE = 5.00
BLIZZARD = 4.25
CONES = 2.50
WATER = 0.75
COFFEE = 1.25
TAX = 0.06
DISCOUNT = 5.00
DISCOUNT_LIMIT = 15.00



def welcome():
    cashier = input("Enter your name: ")
    print(f'Welcome {cashier}! Please take the customers order. Answer all yes or no questions with "yes" or "no" and enter any and all numbers as whole numbers.')
    customer_name = input("Enter customers last name: ")
    return cashier, customer_name


def food_order():
    blizz_num = int(input("How many blizzards? "))
    blizzard = blizz_num * BLIZZARD

    cone_num = int(input("How many cones? "))
    cones = cone_num * CONES

    sun_num = int(input("How many sundaes? "))
    sundaes = sun_num * SUNDAE

    return blizz_num, cone_num, sun_num, blizzard, cones, sundaes

def drink_order():
    coff_num = int(input("How many coffees? "))
    coffee = coff_num * COFFEE

    wat_num = int(input("How many waters? "))
    water = wat_num * WATER

    return coff_num, wat_num, coffee, water

def collect_discount():
     ask_for_coupon = input("Does the customer have a coupon? (Y/N): ")
     return ask_for_coupon
     

def calculate_total_discount(blizzard, cones, sundaes, coffee, water):
    coupon = DISCOUNT
    total_before = blizzard + cones + sundaes + coffee + water
    total_after_dis = total_before - DISCOUNT
    tax_amount = total_after_dis * TAX
    final_cost = total_after_dis+ tax_amount
    return final_cost, total_after_dis, coupon, tax_amount, total_before

def calculate_tot_no_dis(blizzard, cones, sundaes, coffee, water):
    coupon = 0.00
    total_before = blizzard + cones + sundaes + coffee + water
    total_after_dis = total_before + coupon
    tax_amount = total_before * TAX
    final_cost = total_before + tax_amount
    return coupon, total_before, tax_amount, final_cost, total_after_dis

def print_to_receipt(cashier,customer_name, blizz_num, cone_num, sun_num, coff_num, wat_num, blizzard, cones, sundaes, coffee, water, final_cost, total_after_dis, coupon, tax_amount, total_before):
    filename = (f'{customer_name}.txt')
    with open(filename, "w") as file:
        file.write("Dairy King\n")
        file.write("9701 Germantown Ave\n\n")
        file.write("609-234-5679\n")
        file.write("Hours: Sunday-Saturday 11:00am-10:00pm\n")
        file.write("----------------------------------------------------\n")
        file.write(f'Cashier: {cashier}\n')
        file.write(f'Customer: {customer_name}\n') 
        file.write("----------------------------------------------------\n")
        file.write("----------------------------------------------------\n")
        file.write("Item  \t  Quantity  \t Cost per item  \t Total\n")
        file.write(f' Sundaes  \t {sun_num}  \t\t ${SUNDAE:.2f}  \t\t\t ${sundaes:.2f}\n')
        file.write((f'Blizzards  \t {blizz_num}  \t\t ${BLIZZARD:.2f}  \t\t\t  ${blizzard:.2f}\n'))
        file.write((f'Cones  \t\t {cone_num}  \t\t ${CONES:.2f}\t\t\t\t${cones:.2f}\n'))
        file.write(f'Water  \t\t {wat_num}  \t\t ${WATER:.2f}  \t\t\t  ${water:.2f}\n')
        file.write(f'Coffee     \t{coff_num}  \t\t\t${COFFEE:.2f}  \t\t\t   ${coffee:.2f}\n')
        file.write("----------------------------------------------------\n")
        file.write(f'Total before discount:\t ${total_before:.2f}\n')
        file.write(f'Coupon Discount:\t\t ${coupon:.2f}\n')
        file.write(f'Total after discount:\t ${total_after_dis:.2f}\n')
        file.write(f'Tax:\t\t\t\t\t ${tax_amount:.2f}\n')
        file.write(f'Final Cost:\t\t\t\t ${final_cost:.2f}\n\n')
        file.write("Thanks for shopping. See you soon!")
    print("Receipt saved successfully!")
    print("Receipt location:", os.path.abspath(filename))

        
def main():
    cashier, customer_name = welcome()
    blizz_num, cone_num, sun_num, blizzard, cones, sundaes = food_order()
    coff_num, wat_num, coffee, water = drink_order()
    ask_for_coupon = collect_discount()
    if ask_for_coupon == "Y":
        final_cost, total_after_dis, coupon, tax_amount, total_before = calculate_total_discount(blizzard, cones, sundaes, coffee, water)
    else:
        coupon, total_before, tax_amount, final_cost, total_after_dis = calculate_tot_no_dis(blizzard, cones, sundaes, coffee, water)

        

    print_to_receipt(cashier,customer_name, blizz_num, cone_num, sun_num, coff_num, wat_num, blizzard, cones, sundaes, coffee, water, final_cost, total_after_dis, coupon, tax_amount, total_before)

main()


