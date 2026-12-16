
from pyscript import document

non_metals = {
    "H": {
        "name": "Hydrogen",
        "atomic_number": 1,
        "atomic_mass": 1.008
    },
    "C": {
        "name": "Carbon",
        "atomic_number": 6,
        "atomic_mass": 12.011
    },
    "N": {
        "name": "Nitrogen",
        "atomic_number": 7,
        "atomic_mass": 14.007
    },
    "O": {
        "name": "Oxygen",
        "atomic_number": 8,
        "atomic_mass": 15.999
    },
    "P": {
        "name": "Phosphorus",
        "atomic_number": 15,
        "atomic_mass": 30.974
    },
    "S": {
        "name": "Sulfur",
        "atomic_number": 16,
        "atomic_mass": 32.06
    },
    "Se": {
        "name": "Selenium",
        "atomic_number": 34,
        "atomic_mass": 78.971
    }
}

def check_element(e):
    symbol = document.getElementById("symbol").value.strip().capitalize()

    result = document.getElementById("result")

    if symbol in non_metals:
        element = non_metals[symbol]

        result.innerHTML = f"""
            <h5><strong>{element['name']}</strong></h5>
            <hr>
            <p><strong>Element Symbol:</strong> {symbol}</p>
            <p><strong>Element Name:</strong> {element['name']}</p>
            <p><strong>Atomic Number:</strong> {element['atomic_number']}</p>
            <p><strong>Atomic Mass:</strong> {element['atomic_mass']}</p>
        """

        result.style.backgroundColor = "#ffef96"
        result.style.color = "#506b53"

    else:
        result.innerHTML = """
            <strong>Element not found!</strong><br>
            This symbol does not exist in the non-metals list.
        """

        result.style.backgroundColor = "#f7e9e6"
        result.style.color = "#ff569a"
