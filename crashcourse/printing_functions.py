def to_print(model, **details):
    printable = {
        "model" : model
    }
    for key, value in details.items():
        printable[key] = value
    print("We have order following models for printing \n")
    for key, value in printable.items():
        print(f"- {key} : {value}")


