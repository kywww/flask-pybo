import locale
locale.setlocale(locale.LC_ALL, '')

# datetime 객체 문자열 템플릿 필터
def format_datetime(value, fmt='%y년 %m월 %d일 %p %I:%M'):
    return value.strftime(fmt)