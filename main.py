import json

def Lexer(someInput):
    
    
    tokensDict=[]
    
    lines = someInput.split('\n')
    for i in lines:
        if i.startswith("tha le"):
            tokensDict.append({'type': 'keyword', 'value':"tha le"})
        elif i.startswith("suna de"):
            tokensDict.append({'type': 'keyword', 'value':"suna de"})
        
    for item in tokensDict:
        if item["type"]=='keyword':
            print(item)

code = """
tha le a = 10
tha le b = 20
tha le sum = a+b
suna de sum
"""
Lexer(code)