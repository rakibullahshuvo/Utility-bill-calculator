user_name=input("Apnar name bolun: ")
uses_unit=float(input("koto unit use korechen: "))
demand_charge=50

if uses_unit<=75:
    unit_bill=uses_unit * 5
elif uses_unit <=200:
    unit_bill = uses_unit * 7
elif uses_unit <=300:
    unit_bill = uses_unit * 8
else:
    unit_bill = uses_unit * 10


total_bill = unit_bill + demand_charge
vat = total_bill * 5 /100
final_bill = total_bill + vat


print(f"1-75 Units: 75 x 5 = Tk",75*5)
print(f"76-200 Units: 75 x 7 = Tk",150 * 7)
print(f"201-300 Units: 300 x 8 = Tk ", 300 *8)
print(f"301- Units: 301 x 10 = Tk ",301 *10 )

print(f"\n{user_name} apni {uses_unit} unit use korechen")
print(f"apnar total bill hoyeche = {final_bill:.2f}")