from tools import crawler, crawl_parser

def main():
    print("Choose Activity Number:\n\tCrawling (1)\n\tParsing (2)\n\tBoth (3)")
    command = int(input("Your Choice: "))

    match command:
        case 1:
            crawler.start_crawling()
        case 2:
            crawl_parser.parse_endpoints()
        case 3:
            crawler.start_crawling()
            crawl_parser.parse_endpoints()

if __name__ == '__main__':
    main()
