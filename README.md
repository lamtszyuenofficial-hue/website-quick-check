# Website Quick-Check

A beginner Python CLI tool that helps users do a fast, basic safety check on a website before trusting it. It checks for suspicious lookalike (non-ASCII) fonts, adjusts a user-given trust score based on weird characters, and flags potentially unsafe sites.

## What It Does
1. **Validates the Website Name:** Keeps asking with a `while` loop until the user enters a non-empty name (using `.strip()` to ignore accidental spaces).
2. **Collects Basic Risk Inputs:**
   - Number of weird words or symbols in the name (`int`)
   - Initial trust score from 0 to 10 (`float`)
   - Whether the site asked for unusual permissions or personal information (`True` / `False`), parsed safely using `.strip().lower()` and `== "true"`
3. **Detects Special / Lookalike Fonts:** Uses `.isascii()` to flag non-English or homoglyph/lookalike characters often used in phishing websites. If detected, the trust score is set to `Unsure (special font detected)` and a warning is printed.
4. **Calculates Final Safety Status:** Subtracts the weird character count from the trust score and uses `if` / `elif` / `else` logic to display a clear status:
   - Warns that the site is **most likely fake** if non-ASCII characters are found
   - Prints **`Status: NOT SAFE!`** if the new trust score is below 5 **or** it requested unusual permissions/personal info
   - Prints **`Status: Looks okay.`** otherwise

## How to Run
Make sure you have Python installed, then run:

```bash
python quick_check.py
```

## Example: Lookalike / special font detected
```text
-----Website quick check-----:
Enter the website name: ɡооɡⅼе-login
How many weird words/symbols are there? 0
Enter the trust level of the website (0-10): 10
Did it ask for unusual permissions or personal information? (True/False): true

--- Results: ---
Website: ɡооɡⅼе-login
New trust score: Unsure (special font detected)
Asked for personal info: True
Warning: It uses a special font or non-English characters!
Status: due to use of special font or non-English characters, This site most likely fake.
```

## What I Learned
- Working with core Python data types (str, int, float, bool) and type casting
- Handling user input safely with .strip(), .lower(), and == comparisons (instead of relying on bool(input()))
- Input validation with while loops
- Detecting non-ASCII lookalike characters with .isascii()
- Avoiding type comparison errors using if / elif / else control flow

## Author
Created by Kirsty (@lamtszyuenofficial-hue)



