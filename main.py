
from pyscript import document

my_list = [
    "Rhejz Cabonilas",
    "Maleek Beh",
    "Liam Isaac Estrella",
    "John Nathan Vasallo",
    "Grace Cindy Jung",
    "Renzel Andrei Clarino",
    "Czania Michail Tupaz",
    "Le Van Ahn Dat",

]

def check_candidate(e):
    first_name = document.getElementById("first_name").value.strip()
    last_name = document.getElementById("last_name").value.strip()

    full_name = first_name + " " + last_name

    is_member = full_name.casefold() in [
        name.casefold() for name in my_list
    ]

    messages = {
        True: "Congratulations " + full_name +
              "! You are now part of the Magical Girls!",
        False: "Sorry " + full_name +
               ", you haven't made your Magical Girl wish yet:<"
    }

    result = document.getElementById("result")
    result.innerHTML = messages[is_member]

    result.style.backgroundColor = (
        "#ffef96" if is_member else "#f7e9e6"
    )
    result.style.color = "#ff70ac"
