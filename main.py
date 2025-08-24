from tools import crawler, crawl_parser

def main():
    print("Choose Activity Number:\n\tCrawling (1)\n\tParsing (2)\n\tBoth (3)")
    command = int(input("Your Choice: "))

    match command:
        case 1:
            crawler.start_crawling()
            crawler.export_results()
        case 2:
            crawl_parser.parse_endpoints()
        case 3:
            crawler.start_crawling()
            crawler.export_results()
            crawl_parser.parse_endpoints()

if __name__ == '__main__':
    main()

# add response size to the dictionary
# skip if response size is the same