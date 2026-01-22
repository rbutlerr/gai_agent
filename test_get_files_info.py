from functions.get_files_info import get_files_inf


def print_case(input_dir, result):
    return_dir = input_dir
    if input_dir == ".":
        return_dir = "current"

    print(f"Result for {return_dir} directory:")
    result_print = result.split("\n")
    for line in result_print:
        print(f"  {line}")





def main():
    test_cases = [
            ["calculator", "."],
            ["calculator", "pkg"],
            ["calculator", "/bin"],
            ["calculator", "../"]
    ]
    
    for case in test_cases:
        print_case(case[-1], get_files_inf(case[0],case[-1]))















if __name__ == "__main__":
    main()
