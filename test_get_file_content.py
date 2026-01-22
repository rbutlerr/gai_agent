from functions.get_file_content import get_file_content

def print_case(input_dir, result):
    print(f"Result for {input_dir}")
    print(f"Output Length: {len(result)}")
    print(f"Last line: {result[-1000:]}")



def main():
    test_cases = [
            ["calculator","lorem.txt"],
            ["calculator", "main.py"],
            ["calculator", "pkg/calculator.py"],
            ["calculator", "/bin/cat"],
            ["calculator", "pkg/does_not_exist.py"]
    ]

    for case in test_cases:
        print_case(case[-1], get_file_content(case[0], case[-1]))









if __name__ == "__main__":
    main()
