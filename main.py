from flask import Flask, render_template, request
from data import filmy

app = Flask(__name__)


@app.route('/')
def home():
    return "Hello, World!"


@app.route('/filmy')
def get_filmy():
    hledat = request.args.get("hledat", "")
    zanr = request.args.get("zanr", "")
    razeni = request.args.get("razeni", "")

    filtr_filmy = []
    for film in filmy.values():
        if hledat in film['nazev'] and (zanr == "" or film['zanr'] == zanr):
            filtr_filmy.append(film)

    zanry = []
    for film in filmy.values():
        if film['zanr'] not in zanry:
            zanry.append(film['zanr'])

    if razeni == "rok_asc":
        filtr_filmy.sort(key=lambda x: x['rok'])
    elif razeni == "rok_desc":
        filtr_filmy.sort(key=lambda x: x['rok'], reverse=True)
    elif razeni == "hodnoceni_asc":
        filtr_filmy.sort(key=lambda x: x['hodnoceni'])
    elif razeni == "hodnoceni_desc":
        filtr_filmy.sort(key=lambda x: x['hodnoceni'], reverse=True)
    
    return render_template(
        'filmy.html',
        filmy=filtr_filmy, 
        zanry=zanry,
        hledat=hledat,
        vybrany_zanr=zanr,
        razeni=razeni
    )


if __name__ == '__main__':
    app.run(debug=True)
