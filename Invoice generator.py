import json
import os

file_name ="invoices.json"

if os.path.exists(file_name):
  with open(file_name,"r")as f:
    invoice=json.load(f)

else:
  invoice=[]

while True:
  print("billing..")
  print("1.create new invoice,2.view history,3.exit")

  choice=input("enter choice: ")
  if choice=="1":
    client=input("enter client name: ")
    project=input("project: ")
    price=int(input("price?"))

    tax=0.18 #18% tax
    tax_amount=price*tax
    total=price+tax_amount

    invoice.append({
          "client":client,
          "project":project,
          "price":price,
           "tax":tax,
            "total":total})

    print(f"""invoice for {client.upper()}:
          base price:{price:.2f}, tax:{tax:.2f},Total:{total:.2f}""")

    with open(file_name,"w")as f:
      json.dump(invoice,f,indent=4)

  elif choice=="2":
    if not invoice:
       print("no invoice found")
    else:
       for inv in invoice:
         print(f"client:{inv['client']},| Total:{inv['total']:.2f}")

  elif choice=="3":
    break

  else:
    print("invalid")
