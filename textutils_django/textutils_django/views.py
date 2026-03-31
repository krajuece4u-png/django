
from django.http import HttpResponse    
from django.shortcuts import render


def index(request):
    
    return render(request, 'index.html')


def about(request):
    params = {'app_name': 'About TextUtils'}
    return render(request, 'about.html', params)

def analyze(request):

    djtext = request.POST.get('text') or 'Default'
    caseoption = request.POST.get('caseoption') or 'off'
    puncttuation = request.POST.get('punctuation') or 'off'
    extraspaces = request.POST.get('extraspaces') or 'off'
    charcount = request.POST.get('charcount') or 'off'

    analyzed_text = djtext
    FN_analyzed_text = ''
    text_opreation = ''
    punchuation_char = '''!()-[]{};:'"\,<>./?@#$%^&*_~'''

    if puncttuation == 'on':
        text_opreation = 'Remove Punctuation'
        for char in analyzed_text:
            if char not in punchuation_char:
                FN_analyzed_text = FN_analyzed_text + char
        analyzed_text = FN_analyzed_text

    if caseoption == 'uppercase':
        text_opreation = text_opreation + ' + Change To Uppercase'
        analyzed_text = analyzed_text.upper()
    elif caseoption == 'lowercase':
        text_opreation = text_opreation + ' + Change To Lowercase'
        analyzed_text = analyzed_text.lower()
    
    if extraspaces == 'on':
        text_opreation = text_opreation + ' + Remove Extra Spaces'
        print(text_opreation)
        analyzed_text = " ".join(analyzed_text.split())

    if charcount == 'on':
        text_opreation = text_opreation + ' + Character Count'
        analyzed_text = analyzed_text + "\n\n\nTotal Character Count : " + str(len(analyzed_text))

    params =   {'text':text_opreation, 'analyzed_text':analyzed_text} 

    return render(request, 'analyze.html', params)


