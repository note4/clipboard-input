
from pypinyin import lazy_pinyin

def match(keyword, text):
    keyword = keyword.lower().strip()
    if not keyword:
        return True
    if keyword in text.lower():
        return True
    py = "".join(lazy_pinyin(text)).lower()
    return keyword in py
