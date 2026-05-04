from app.extractor import extract_record


def main():
    print("LangChain Structured Data Extraction API")
    print("Paste unstructured business text or type 'exit' to quit.")
    print()

    while True:
        user_input = input("Text to extract: ").strip()

        if user_input.lower() in {"exit", "quit"}:
            print("Goodbye.")
            break

        if len(user_input) < 10:
            print("Please enter at least 10 characters.")
            continue

        record = extract_record(user_input)

        print()
        print(record.model_dump_json(indent=2))
        print()


if __name__ == "__main__":
    main()