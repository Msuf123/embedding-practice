import re
def read_file():
    with open("the-verdict.txt","r",encoding="utf-8") as f:
        text=f.read()
        
        preprocessed = re.split(r'([,.:;?_!"()\']|--|\s)', text)
        preprocessed = [item.strip() for item in preprocessed if item.strip()]
        all_words=sorted(set(preprocessed))
        vocab_size=len(all_words)
        print(vocab_size)

