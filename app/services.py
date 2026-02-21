def analyze_text(content: str):
    """
    Простий аналіз тексту:
    - кількість речень
    - кількість слів
    - кількість абзаців
    """
    sentences = content.count('.') + content.count('!') + content.count('?')
    words = len(content.split())
    paragraphs = content.count('\n\n') + 1
    return {
        "sentences": sentences,
        "words": words,
        "paragraphs": paragraphs
    }
