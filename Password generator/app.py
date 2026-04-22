from flask import Flask, render_template, request    #Flask is A web framwork- it connects python backend proccessing to webpage, render_template is used to render HTML templates, request is used to handle form data
import random
import string

app = Flask(__name__)   #Normal way to create a Flask app, __name__ is the name of the current module.


def generate(length, use_symbols, use_upper, use_lower, use_digits):
    char = ""

    if use_upper:
        char += string.ascii_uppercase
    if use_lower:
        char += string.ascii_lowercase
    if use_digits:
        char += string.digits
    if use_symbols:
        char += string.punctuation

    if char == "":
        return None

    password = ""
    for i in range(length):
        password += random.choice(char)

    return password


def strength_check(password):
    has_upper = any(char.isupper() for char in password)
    has_lower = any(char.islower() for char in password)
    has_digit = any(char.isdigit() for char in password)
    has_symbol = any(char in string.punctuation for char in password)

    score = 0

    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if has_upper:
        score += 1
    if has_lower:
        score += 1
    if has_digit:
        score += 1
    if has_symbol:
        score += 1

    score_percentage = (score / 6) * 100

    if score_percentage >= 70:
        return "You have a strong password"
    elif score_percentage >= 50:
        return "You have a moderate password"
    elif score_percentage >= 30:
        return "You have a weak password"
    else:
        return "You have a really weak password"


@app.route("/", methods=["GET", "POST"])      # "/" means the homepage so this code runs in the local homepage
def home(): #when ever the user goes to "/" flask runs this function                            
    generated_password = ""                          #GET just displays the webpage  #POST submits a form, process it
    generated_strength = ""
    checked_password = ""
    checked_strength = ""               #defining variables

    if request.method == "POST":               #check if form was submitted
        form_type = request.form.get("form_type")     #gets the value from the form     #.get() safely gets the value from the form

        if form_type == "generate":
            length = int(request.form["length"])        #int() because request.form returns string
            use_symbols = "symbols" in request.form
            use_upper = "upper" in request.form
            use_lower = "lower" in request.form       #A checkbox only appears in request.form if it was checked.
            use_digits = "digits" in request.form       #True or False

            generated_password = generate(length, use_symbols, use_upper, use_lower, use_digits)    #Makes the password

            if generated_password is None:     #Validation
                generated_password = "Please select at least one option."
            else:
                generated_strength = strength_check(generated_password)   #Checks the strength

        elif form_type == "check":
            checked_password = request.form["user_password"]  #Get a password from the input with name="user_password"
            checked_strength = strength_check(checked_password)

    return render_template(        #open index.html and send these values into it
        "index.html",
        generated_password=generated_password,
        generated_strength=generated_strength,
        checked_password=checked_password,
        checked_strength=checked_strength       
    )


if __name__ == "__main__":
    app.run(debug=True)


#run the Flask 
#debug=True helps while coding because it shows errors and updates automatically