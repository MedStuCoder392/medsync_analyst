import requests
#this is basically for the autocomplete
def get_suggestions(term):
    url = f"https://rxnav.nlm.nih.gov/REST/approximateTerm.json?term={term}&maxEntries=5"
    try:
        response = requests.get(url)
        data = response.json()
        candidates = data.get('approximateGroup', {}).get('candidate', [])
        return [item.get('name') for item in candidates if item.get('name')]
    except:
        return []
#then the regular api call
def check_interaction(med_a, med_b):
    url = f"https://api.fda.gov/drug/event.json?search=patient.drug.medicinalproduct:{med_a}+AND+patient.drug.medicinalproduct:{med_b}&limit=5"
    try:
        response = requests.get(url)
        if response.status_code != 200:
            return "No reports found for this combination."
        
        data = response.json()
        total_reports = data.get('meta', {}).get('results', {}).get('total', 0)
        
        if total_reports == 0:
            return "No adverse event reports found."
            
        reactions = data['results'][0]['patient']['reaction']
        reaction_list = [r['reactionmeddrapt'].capitalize() for r in reactions]
        return list(set(reaction_list)) # Returns unique list for bullets
    except:
        return "Could not retrieve data."