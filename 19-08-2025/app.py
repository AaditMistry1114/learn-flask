from flask import Flask, render_template

app = Flask(__name__)

'''
today learned how to switch between multiple pages
also used button (anchor tag) to link home and about page.
* Also learnt today that always name your home page as index.html
so that whenever / is used it goes back to homepage *
'''

@app.route('/')
def home():
    return render_template('index.html')


@app.route('/about')
def about():
    return render_template('about.html')

if __name__ == "__main__":
    app.run(debug=True)