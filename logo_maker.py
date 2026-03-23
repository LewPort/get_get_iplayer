def get_text():
    title = input("Name of program: ")
    author = input("Name of author: ")
    return (title, author)
    
def make_spaced_title(title):
    spaced_title = ''
    for i in title:
        spaced_title += (i + ' ')
    return spaced_title[:-1]

def return_logo(text):
    title, author = text
    spaced_title = make_spaced_title(title)
    title_width = len(spaced_title)
    top = "_" * (title_width + 4)
    middle = "|" + (" " * (title_width + 2)) + "|"
    title_line = "| " +spaced_title + " |"
    author_line = "| " + " "*(title_width - len(author) -3) + "by " + author + " |"
    bottom = "|" + "_"*(title_width + 2) +"|"
    return f'''{top}
{middle}
{title_line}
{author_line}
{bottom}'''
