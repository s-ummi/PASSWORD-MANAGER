from flask import Flask, render_template, request
import secrets
import string

app = Flask(__name__)


def generate_password(length, use_uppercase, use_lowercase,
                      use_numbers, use_symbols):

    characters = ""

    if use_uppercase:
        characters += string.ascii_uppercase

    if use_lowercase:
        characters += string.ascii_lowercase

    if use_numbers:
        characters += string.digits

    if use_symbols:
        characters += "!@#$%^&*()-_=+[]{};:,.?/"

    # Prevent password generation with no character options
    if not characters:
        return ""

    password = "".join(
        secrets.choice(characters)
        for _ in range(length)
    )

    return password


@app.route("/", methods=["GET", "POST"])
def home():

    password = ""
    error = ""

    length = 16
    use_uppercase = True
    use_lowercase = True
    use_numbers = True
    use_symbols = True

    if request.method == "POST":

        try:
            length = int(request.form.get("length", 16))

            use_uppercase = "uppercase" in request.form
            use_lowercase = "lowercase" in request.form
            use_numbers = "numbers" in request.form
            use_symbols = "symbols" in request.form

            if length < 4 or length > 100:
                error = "Password length must be between 4 and 100."

            elif not any([
                use_uppercase,
                use_lowercase,
                use_numbers,
                use_symbols
            ]):
                error = "Select at least one character type."

            else:
                password = generate_password(
                    length,
                    use_uppercase,
                    use_lowercase,
                    use_numbers,
                    use_symbols
                )

        except ValueError:
            error = "Please enter a valid password length."

    return render_template(
        "index.html",
        password=password,
        error=error,
        length=length,
        use_uppercase=use_uppercase,
        use_lowercase=use_lowercase,
        use_numbers=use_numbers,
        use_symbols=use_symbols
    )


if __name__ == "__main__":
    app.run(debug=True)