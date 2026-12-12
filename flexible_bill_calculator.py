def calculate_total(*bill):
  return sum(bill)

print(calculate_total(500, 1000, 2000, 3000))



def customer_details(**kwargs):
  for key, value in kwargs.items():
    print(f"{key}: {value}")
customer_details(
    name="Vinay",
    city="Chennai",
    payment="UPI"
)


def generate_bill(*args,**kwargs):
  print("FINAL BILL")
  print(f"Name: {kwargs['name']}")
  print(f"Payment: {kwargs['payment']}")
  print(f"Total Count {len(args)}")
  print(f"Total Bill: ₹{calculate_total(*args)}")

generate_bill(
    500, 1000, 2000,
    name="Vinay",
    payment="UPI"
)