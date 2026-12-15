from flask import Flask, render_template

app = Flask(__name__)

pokedex = [
  {
    'code': '0214',
    'name': 'Heracross',
    'height': '4\' 11\"',
    'weight': '119.0 lbs',
    'details': 'It loves sweet nectar. To keep all the nectar to itself, it hurls rivals away with its prized horn.',
    'image_url': 'https://www.pokemon.com/static-assets/content-assets/cms2/img/pokedex/full/214.png'
  },
  {
    'code': '0352',
    'name': 'Kecleon',
    'height': '3\' 03\"',
    'weight': '48.5 lbs',
    'details': 'It changes its hue to blend into its surroundings. If no one takes notice of it for too long, it will pout and never reveal itself.',
    'image_url': 'https://www.pokemon.com/static-assets/content-assets/cms2/img/pokedex/full/352.png'
  },
  {
    'code': '0258',
    'name': 'Mudkip',
    'height': '1\' 04\"',
    'weight': '16.8 lbs',
    'details': 'It has the power to crush large boulders into pieces. To rest, it buries itself in mud at the bottom of a river.',
    'image_url': 'https://www.pokemon.com/static-assets/content-assets/cms2/img/pokedex/full/258.png'
  }
]

@app.route('/')
def index():
  return render_template('index.html', title='Pokemon Home Page', pokedex=pokedex)

@app.route('/pokedex/new')
def new_pokemon():
  return render_template('new_pokemon.html', title='New Pokemon Page')

@app.route('/about')
def about():
  return render_template('about.html', title='About Page', name='Suriyon Saramul')