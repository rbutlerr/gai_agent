from functions.write_file import write_file





def run_test(wdir, filepath, content):
    print(f"Test File: {filepath}")
    print(f"Test Content: {content}")
    print(write_file(wdir, filepath, content))










def main():
    test_cases = [
            ["calculator", "lorem.txt", "wait, this isn't lorem ipsum"],
            ["calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"],
            ["calculator", "/tmp/temp.txt", "this should not be allowed"]
        ]
    for case in test_cases:
        run_test(case[0], case[1], case[2])














if __name__ == "__main__":
    main()
