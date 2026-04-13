import os
import requests
from flask import Flask, render_template, request, jsonify
from services.drug_api import check_interaction, get_suggestions

app = Flask(__name__)

app.config['SECRET_KEY'] = os.environ.get('SECRET_KEY', 'dev-key-123')

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/check', methods=['POST'])
def check():
    drug1 = request.form.get('drug1')
    drug2 = request.form.get('drug2')
    
    result = check_interaction(drug1.strip(), drug2.strip())
    
    if isinstance(result, list):
        return render_template('index.html', reactions=result, d1=drug1, d2=drug2)
    else:
        return render_template('index.html', error=result)

@app.route('/autocomplete')
def autocomplete():
    query = request.args.get('q', '').strip()
    if len(query) < 2: 
        return jsonify([])
    
    # FETCH SUGGESTIONS
    raw_suggestions = get_suggestions(query)
    
    # This removes duplicates like "ASPIRIN" and "aspirin"
    clean_suggestions = sorted(list({name.title() for name in raw_suggestions}))
    
    return jsonify(clean_suggestions)

if __name__ == "__main__":
    app.run(debug=True)