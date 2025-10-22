# The US Constitution is the supreme law of the land in the United States, outlining the framework for the federal government's structure and powers. It establishes three branches of government—the Legislative (Congress), Executive (President), and Judicial (Supreme Court)—and sets limits on governmental power while protecting citizens' fundamental rights. Written in 1787, it begins with "We the People," signifying the government's power derives from its citizens, and has been amended over time to address the nation's changing needs.
# Your challenge is to analyze the text of the US Constitution, specifically the Preamble and Article I, sort the unique words and tell me what the first five words are. To avoid any error, use the data in the document below.
# https://www.archives.gov/founding-docs/constitution-transcript
# Exclude non-words such as (, ), numbers and periods. Also, handle case so "All" and "all" are treated as the same word.

filename = "constitution.txt"
fh = open(filename)

# Create an empty list for unique words
unique_words = []

# Read each line in the file
for line in fh:

    # Split the line into words


    # For each word in the line

        # If the word is not already in the list, add it


# Sort the list alphabetically


# Print the sorted list
print(unique_words)