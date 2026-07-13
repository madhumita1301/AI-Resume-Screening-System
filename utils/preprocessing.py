import re

def clean_resume(text):

    # Remove URLs
    text = re.sub(r'http\S+\s*', ' ', text)

    # Remove RT and CC
    text = re.sub(r'RT|cc', ' ', text)

    # Remove hashtags
    text = re.sub(r'#\S+', '', text)

    # Remove mentions
    text = re.sub(r'@\S+', ' ', text)

    # Remove punctuation
    text = re.sub(r'[^\w\s]', ' ', text)

    # Remove non-ASCII characters
    text = re.sub(r'[^\x00-\x7f]', ' ', text)

    # Remove extra spaces
    text = re.sub(r'\s+', ' ', text)

    return text.lower().strip()