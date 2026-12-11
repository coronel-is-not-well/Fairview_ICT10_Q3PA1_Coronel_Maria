from pyscript import document, display

def Submit (e): #function when the button gets clicked

    try:
        FPrice = float(document.getElementById("Price").value) 
        FQuantity = int(document.getElementById("Quantity").value) # gets the values inputted by the user

        if FQuantity <= 0:
            display("Quantity must at least be 1.", target="Results") # if the user inputs 0, it will say this; compares the integer quantity to 0

        else:
            Total = FPrice * FQuantity # if not 0, then it multiplies the float price to the integer quantity

            if Total >= 200:
                Total = Total - (Total * 0.1) # if inputted value is more or equal to 200, then they will get a 10 percent discount

            elif Total >= 100:
                Total = Total - (Total * 0.05) # if inputted value is more or equal to 200, then they will get a 5 percent discount

            else:
                Total = Total # if it doesn't align with the conditions above, then it will just stay the same with no discount

            display("Final total: ", round(Total, 2), target="Results") # displays to main page

    except ValueError:
        display("Please enter numbers only.", target="Results") # if user doesn't input a number 
