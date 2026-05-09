from pyscript import document

CONSTANT_CLASSMATES = [ # constant classmates list
    {"name": "Mary Daed", "grade": "Grade 10 - Topaz", "subject": "Mathematics"},
    {"name": "Zion Fabul", "grade": "Grade 10 - Topaz", "subject": "Science"},
    {"name": "Victor Gorom", "grade": "Grade 10 - Topaz", "subject": "English"},
    {"name": "Alfred Taruc", "grade": "Grade 10 - Topaz", "subject": "History"},
    {"name": "Audrey Dumaguing", "grade": "Grade 10 - Topaz", "subject": "Physical Education"},
]

added_classmates = [] # list to store classmates added through the form input

def get_input_value(field_id: str) -> str: # function to retrieve and clean input field value
    """Retrieve and clean input field value."""
    return document.getElementById(field_id).value.strip()


def set_output(message: str): # function to display a message in the output area
    """Display a message in the output area."""
    document.getElementById("output").innerHTML = message


def clear_inputs(): # function to clear all input fields
    """Clear all input fields."""
    for field in ["name", "grade", "subject"]:
        document.getElementById(field).value = ""

def add_classmate(event): # function to add classmate from form input
    """Add a new classmate from form input."""
    name, grade, subject = (get_input_value("name"),
                            get_input_value("grade"),
                            get_input_value("subject"))

    if all([name, grade, subject]): # check if all fields are filled
        added_classmates.append({"name": name, "grade": grade, "subject": subject})
        set_output(f"✓ Successfully added {name}!")
        clear_inputs()
        show_classmates(None)
    else: # if any field is empty, prompt user to fill all fields
        set_output("Please fill in all fields.")


def show_classmates(event): # function to display all classmates (constant and added) in the list
    """Display all classmates (constant + added)."""
    classmates = CONSTANT_CLASSMATES + added_classmates
    html = "<h3>Classmates List:</h3><div style='text-align:left; display:inline-block;'>"

    for c in classmates:
        html += f"<p>Hi! I'm {c['name']} from {c['grade']}, and my favorite subject is {c['subject']}.</p>"

    html += "</div>"
    document.getElementById("classmate-list").innerHTML = html