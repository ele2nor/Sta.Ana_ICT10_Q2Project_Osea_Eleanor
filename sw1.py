# Seatwork 1 - Volleyball Varsity Player Checker
from pyscript #type: ignore import document


def candidate_checker(event=None):
    """Verify if the entered candidate is in the club_members list."""
    club_members = [
        "chi kawa",
        "chloe bennett",
        "dawn brown",
        "giselle uri",
        "lina paige",
        "luna poppy",
        "harie bowe",
    ]

    # Retrieve user input values
    f_name = document.getElementById("first_name").value #type: ignore
    l_name = document.getElementById("last_name").value #type: ignore
    candidate = f"{f_name} {l_name}".strip()

    # Check if candidate name matches any member in the list
    member_checker = candidate.lower() in [
        member.lower() for member in club_members
    ]

    # Map boolean result to display message
    messages = {
        True: f"CONGRATS {candidate}! You are in the varsity!",
        False: f"Sorry {candidate} but you didnt get into the varsity.",
    }

    document.getElementById("result_area").innerHTML = messages[member_checker] #type: ignore