from tools.crawler import start_crawling
from tools.rce_2_revshell import rce_to_revshell

def main():
    print("Choose Activity Number:\n\tCrawling (1)\n\tTry Rev Shell (2)")
    command = int(input("Your Choice: "))

    match command:
        case 1:
            start_crawling()
        case 2:
            rce_to_revshell()

if __name__ == '__main__':
    main()

# add response size to the dictionary
# skip if response size is the same