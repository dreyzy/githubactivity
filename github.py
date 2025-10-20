filename = input("Enter the filename: ")

while True:
    print("\nMenu:")
    print("1. Read file contents")
    print("2. Append data")
    print("3. Delete data")
    print("4. Update data")
    print("5. Exit")

    selectMenu = int(input("Enter a number: "))

    if selectMenu == 1:
        with open(filename, "r") as file:
            lines = [line.strip() for line in file]
        print(lines)

    elif selectMenu == 2:
        data = input("Enter data to append: ")
        with open(filename, "a") as file:
            file.write(data + "\n")
        print("Data Appended.")

    elif selectMenu == 3:
        with open(filename, "r") as file:
            lines = [line.strip() for line in file]

        for i, item in enumerate(lines, 1):
            print(f"{i}. {item}")

        num = int(input("Which number to delete? "))

        if 1 <= num <= len(lines):
            removed = lines.pop(num - 1)
            with open(filename, "w") as file:
                for line in lines:
                    file.write(line + "\n")
            print(f"Deleted: {removed}")
        else:
            print("Invalid choice!")

    elif selectMenu == 4:
        with open(filename, "r") as file:
            lines = [line.strip() for line in file]

        for i, item in enumerate(lines, 1):
            print(f"{i}. {item}")

        num = int(input("Which number to update? "))

        if 1 <= num <= len(lines):
            new_data = input("Enter new data: ")
            lines[num - 1] = new_data
            with open(filename, "w") as file:
                for line in lines:
                    file.write(line + "\n")
            print("Data Updated.")
        else:
            print("Invalid choice!")

    elif selectMenu == 5:
        print("Exiting program...")
        break

    else:
        print("Invalid option! Please try again.")

