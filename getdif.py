import json
import requests

app_id = 'faec2b2e'
app_key = "d27d144216c365fd2f523fc45ae9733a"
language = "en-gb"

def getdefinitions(word_id):
    respons = {}
    definitions = []
    try:
        url = "https://od-api-sandbox.oxforddictionaries.com/api/v2/entries/" + language + "/" + word_id.lower()
        r = requests.get(url, headers={'app_id': app_id, 'app_key': app_key})
        response = r.json()
        senses = response['results'][0]['lexicalEntries'][0]['entries'][0]['senses']
        for sense in senses:
            definitions.append(f" {sense['definitions'][0]}")
            respons['definitions'] = '\n'.join(definitions)
        if response["results"][0]["lexicalEntries"][0]["entries"][0]["pronunciations"][0].get('audioFile'):
            respons['audiofile'] = response["results"][0]["lexicalEntries"][0]["entries"][0]["pronunciations"][0]['audioFile']
        return respons
    except:
        respons['definitions'] = 'bunday soz mavjud amas'
        return respons
