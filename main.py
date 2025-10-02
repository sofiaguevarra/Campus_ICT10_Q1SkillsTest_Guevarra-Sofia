from pyscript import display
#prices (tuple)
baked_pasta = 120
french_fries = 30
corndog = 60
icedtea = 25
lemonade = 20

def create_order():
    name = Element("name").element.value
    address = Element("address").element.value
    contact = Element("contact").element.value

#this is for the order summary
    summary = (
        "Order for: " + name.title() + "<br>"  
        "Address: " + address + "<br>"
        "Contact: " + contact + "<br>"
        "Items: Pasta, Iced Tea<br>"
        "Total: ₱" + str(total) 
    )

    display(summary, target="output")