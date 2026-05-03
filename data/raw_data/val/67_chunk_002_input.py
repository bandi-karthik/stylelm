def clear_output_files(train_path, validation_path):
    for path in (train_path, validation_path):
        with open(path, "w", encoding="utf-8"):
            pass


def append_clean_pdf_text(pdf_path, output_path):
    parsed_text = parser.from_file(pdf_path).get("content", "") or ""
    cleaned_text = clean_text(parsed_text)
    with open(output_path, "a", encoding="utf-8") as output_file:
        output_file.write(cleaned_text + "\n")


if __name__ == "__main__":
    train_output = "data/corpus/Final_Train_Text.txt"
    validation_output = "data/corpus/Final_Val_Text.txt"
    clear_output_files(train_output, validation_output)

    file_index = 1
    while True:
        if file_index > 10:
            pdf_path = f"data/raw_pdf{file_index}.pdf"
            output_path = validation_output
        else:
            pdf_path = f"E:/Projects/Seq2Seq/data/raw_pdf/{file_index}.pdf"
            output_path = train_output

        if not os.path.exists(pdf_path):
            break
        append_clean_pdf_text(pdf_path, output_path)
        file_index += 1
