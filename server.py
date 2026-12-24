from flask import Flask, render_template, request, redirect, url_for, flash

app = Flask(__name__)
# app.secret_key = b'_5#y2L"F4Q8z\n\xec]/'
app.config['SECRET_KEY'] = b'dkeiekjdiej'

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

@app.route('/', methods=['GET', 'POST'])
def index():
  if request.method == 'POST':
    name = request.form['search']
    pokemons = []
    for pokemon in pokedex:
      if name in pokemon['name']:
        pokemons.append(pokemon)
    return render_template('index.html', title='Search Pokemon Page', pokedex=pokemons)    
  return render_template('index.html', title='Pokemon Home Page', pokedex=pokedex)

@app.route('/pokedex/new', methods=['GET', 'POST'])
def new_pokemon():
  if request.method == 'POST':
    code = request.form['code']
    name = request.form['name']
    height = request.form['height']
    weight = request.form['weight']
    details = request.form['details']
    image_url = request.form['image_url']

    pokemon = {
      'code': code,
      'name': name,
      'height': height,
      'weight': weight,
      'details': details,
      'image_url': image_url
    }

    pokedex.append(pokemon)
    flash('Add new pokemon sucessful!', 'success')
    return redirect(url_for('index'))
  return render_template('new_pokemon.html', title='New Pokemon Page')

@app.route('/pokedex/<code>/details')
def pokemon_details(code):
  pokemon = None
  for item in pokedex:
    if item['code'] == code:
      pokemon = item
      break
  return render_template('pokemon_details.html', title='Pokemon Details Page', pokemon=pokemon)

@app.route('/pokedex/<code>/delete', methods=['POST'])
def delete_pokemon(code):
  for pokemon in pokedex:
    if code ==pokemon['code']:
      pokedex.remove(pokemon)
      flash('Delete pokemon sucessful!', 'success')
      break
    flash('Pokemon not found!', 'success')
  return redirect(url_for('index'))

@app.route('/pokedex/<code>/edit', methods=['GET', 'POST'])
def edit_pokemon(code):
  pokemon = None
  for item in pokedex:
    if code == item['code']:
      pokemon = item
      break
  if request.method == 'POST':
    name = request.form['name']
    height = request.form['height']
    weight = request.form['weight']
    details = request.form['details']

    pokemon['name'] = name
    pokemon['height'] = height
    pokemon['weight'] = weight
    pokemon['details'] = details
    flash('Update pokemon sucessful!', 'success')
    return redirect(url_for('index'))

  return render_template('edit_pokemon.html', title='Edit Pokemon Page', pokemon=pokemon)

@app.route('/about')
def about():
  return render_template('about.html', title='About Page', name='Philaiwan Pho-ok')