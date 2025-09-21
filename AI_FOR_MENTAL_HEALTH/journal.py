def save_journal(entry):
    with open("journal.txt", "a") as file:
        file.write(entry + "\n---\n")
    return "Your entry has been saved."
