if __name__ == "__main__":

    all_files = True
    i = 1

    f= open("data\corpus\Final_Val_Text.txt", 'w')
    f.close()

    f= open("data\corpus\Final_Train_Text.txt", 'w')
    f.close()

    while all_files:
        if i>10:

            pdf_path = "data\raw_pdf" + str(i) + '.pdf'
            if not os.path.exists(pdf_path):
                break

            raw = parser.from_file(pdf_path).get('content', '') or ''
            result = clean_text(raw)

            with open("data\corpus\Final_Val_Text.txt", 'a', encoding='utf-8') as f:
                f.write(result + '\n')
        else:
            pdf_path = "E:/Projects/Seq2Seq/data/raw_pdf/" + str(i) + '.pdf'
            if not os.path.exists(pdf_path):
                break

            raw = parser.from_file(pdf_path).get('content', '') or ''
            result = clean_text(raw)

            with open("data\corpus\Final_Train_Text.txt", 'a', encoding='utf-8') as f:
                f.write(result + '\n')


        i = i + 1
