print("-----Website quick check-----:")
name=input("Enter the website name: ").strip()
while name == "":
    print("You didn't type anything!")
    name = input("Enter the website name: ").strip()

werid=int(input("How many weird words/symbols are there?"))
trust=float(input('Enter the trust level of the website (0-10):'))
daaa = input("Did it ask for unusual permissions or personal information?(True/False):").strip().lower()
data = (daaa == "true")
ok="Status: Looks okay."

# New score
new_trust = trust - werid
if not name.isascii():
    new_trust = "Unsure (special font detected)"

#\n is like pressing Enter opening a new blank
print("\n--- Results: ---")
print(f"Website: {name}")
print(f"New trust score: {new_trust}")
print(f"Asked for personal info: {data}")

# Check 1: Special/lookalike font
if not name.isascii():
    print("Warning: It uses a special font or non-English characters!")
    ok="Status: due to use of special font or non-English characters, This site most likely fake."

# Check 2: Overall safety
if not name.isascii():
    print(ok)
elif new_trust < 5 or data == True:
    print("Status: NOT SAFE!")
else:
    print(ok)




            
  
                  