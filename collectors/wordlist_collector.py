from services import file_service

wordlist = []

def extract_words(html):
    """Extracts words suitable for password brute forcing into a list"""
    pass

def export_wordlist(path):
    """Exports the wordlist collection to a file via file_service"""
    file_service.export_wordlist(wordlist, path)