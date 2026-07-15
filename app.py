from flask import Flask, render_template,request
import pickle
import os
import numpy as np

app = Flask(__name__)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
with open(os.path.join(BASE_DIR, 'popular_books.pkl'), 'rb') as f:
    popular_books = pickle.load(f)
with open(os.path.join(BASE_DIR, 'books.pkl'), 'rb') as f:
    books = pickle.load(f)
with open(os.path.join(BASE_DIR, 'pt.pkl'), 'rb') as f:
    pt = pickle.load(f)
with open(os.path.join(BASE_DIR, 'similarity_scores.pkl'), 'rb') as f:
    similarity_scores = pickle.load(f)


@app.route('/')
def index():
    return render_template(
        'index.html',
        book_name=list(popular_books['Book-Title'].values),
        author=list(popular_books['Book-Author'].values),
        image=list(popular_books['Image-URL-M'].values),
        votes=list(popular_books['no_of_ratings'].values),
        rating=list(popular_books['avg_rating'].values)
    )


@app.route('/recommend')
def recommend_ui():
    return render_template('recommend.html')


@app.route('/recommend_books',methods=['post'])
def recommend():
    user_input = request.form.get('user_input')
    index = np.where(pt.index==user_input)[0][0]
    similar_items = sorted(list(enumerate(similarity_scores[index])),key=lambda x:x[1],reverse=True)[1:5]
    
    data = []
    for i in similar_items:
        item = []
        temp_df = books[books['Book-Title'] == pt.index[i[0]]]
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Title'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Book-Author'].values))
        item.extend(list(temp_df.drop_duplicates('Book-Title')['Image-URL-M'].values))

        data.append(item)
    print(data)
    return render_template('recommend.html',data=data)


if __name__ == '__main__':
    app.run(debug=True)
