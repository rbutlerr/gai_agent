from functions.run_python_file import run_python_file


def run_test(test_list):
    print(f"Running Case {test_list}")
    if test_list[-1] == test_list[1]:
        print(run_python_file(test_list[0], test_list[1]))
    else:
        print(run_python_file(test_list[0], test_list[1], test_list[2]))







def main():
    test_cases = [
            ["calculator", "main.py"],
            ["calculator", "main.py", ["3 + 5"]],
            ["calculator", "tests.py"],
            ["calculator", "../main.py"],
            ["calculator", "nonexistent.py"],
            ["calculator", "lorem.txt"]
    ]
    for case in test_cases:
        run_test(case)















if __name__ == "__main__":
    main()
