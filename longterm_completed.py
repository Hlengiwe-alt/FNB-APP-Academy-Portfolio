import json

# The name of the text file you must create. Do not change it -
# the marker looks for this exact filename.
OUTFILE = "calculations.txt"


def saveJsonFile():
    try:
        with open('newZooAnimals.json', 'w') as NZA:
            toStore = [
                {
                    "name": "bob",
                    "age": 20,
                    "species": "crocodile"
                },
                {
                    "name": "susan",
                    "age": 10,
                    "species": "pigeon"
                }
            ]
            json.dump(toStore, NZA)
    except FileNotFoundError as Fnf:
        print(f"Could not find file {Fnf.filename}")


def saveTextFile(multiple, valueArray, value2):
    # TODO 1: Multiply 'multiple' by every value in valueArray.
    result = multiple
    for v in valueArray:
        result *= v

    # TODO 2: Check for division by zero, then append the results.
    if value2 == 0:
        print("Cannot divide by zero. No information was written to the file.")
        return

    finalAnswer = result / value2

    try:
        # Append mode keeps earlier calculations instead of replacing them.
        with open(OUTFILE, 'a') as outputFile:
            outputFile.write(f"Multiple used: {multiple}\n")
            outputFile.write(f"Values: {valueArray}\n")
            outputFile.write(f"Final answer: {finalAnswer}\n")
            outputFile.write("--------------------\n")
    except OSError as error:
        print(f"Could not write to the file: {error}")


def readTextFile(filename):
    # TODO 3: Open the file and read its contents.
    try:
        with open(filename, 'r') as inputFile:
            contents = inputFile.readlines()

        # TODO 4: Print the contents one line at a time.
        for line in contents:
            print(line, end='')

    except FileNotFoundError:
        print(f"Sorry, the file '{filename}' could not be found.")
    except OSError as error:
        print(f"Could not read the file: {error}")


def demo():
    saveTextFile(5, [1, 3, 5, 7], 0)

    # TODO 5: Save a valid calculation and display the file contents.
    saveTextFile(5, [1, 3, 5, 7], 2)
    readTextFile(OUTFILE)


# =====================================================================
#  DO NOT MODIFY ANYTHING BELOW THIS LINE
#  Press Enter when you click Run to see your program's output.
# =====================================================================
import io
import os
import contextlib


def _quiet(fn, *args):
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf):
        value = fn(*args)
    return buf.getvalue(), value


def _fresh():
    if os.path.exists(OUTFILE):
        os.remove(OUTFILE)


def _main():
    try:
        test = input().strip()
    except EOFError:
        test = ""

    if test in ("", "demo"):
        demo()
        return

    try:
        if test == "1":
            _fresh()
            _quiet(saveTextFile, 5, [1, 3, 5, 7], 2)
            text = open(OUTFILE).read() if os.path.exists(OUTFILE) else ""
            print("262.5" in text)

        elif test == "2":
            _fresh()
            _quiet(saveTextFile, 5, [1, 3, 5, 7], 2)
            text = open(OUTFILE).read() if os.path.exists(OUTFILE) else ""
            print(all(str(v) in text for v in (1, 3, 5, 7)))

        elif test == "3":
            out, _ = _quiet(saveTextFile, 5, [1, 3, 5, 7], 0)
            print("survived", len(out.strip()) > 0)

        elif test == "4":
            _fresh()
            _quiet(saveTextFile, 5, [1, 3, 5, 7], 2)
            out, _ = _quiet(readTextFile, OUTFILE)
            print("262.5" in out)

        elif test == "5":
            out, _ = _quiet(readTextFile, "no_such_file_12345.txt")
            print("survived", len(out.strip()) > 0)

        else:
            print("unknown test")

    except Exception as error:
        print("ERROR:", type(error).__name__)


if __name__ == "__main__":
    _main()
