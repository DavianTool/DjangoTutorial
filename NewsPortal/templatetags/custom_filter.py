import re
from django import template

register = template.Library()

# В списке UNCENSORED_LIRYC хранятся слова, которые не желательны для отображения
UCENSORED_LIRYC = {'потребление', 'новая',}

@register.filter(name="censor")
def censor(value):
    # Защита на случай, если в фильтр передадут не строку (например, число или None)
    if not isinstance(value, str):
        return value

    def mask_word(match):
        word = match.group(0)
        if word.lower() in UCENSORED_LIRYC:
            return word[0] + "*" * (len(word) - 1)
        return word

    return re.sub(r"\b\w+\b", mask_word, value)

