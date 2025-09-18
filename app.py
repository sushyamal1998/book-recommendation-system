from flask import Flask, render_template, request
import pickle
import numpy as np

app = Flask(__name__)


popular_df = pickle.load(open("popular.pkl", "rb"))
pt = pickle.load(open('pt.pkl','rb'))
books = pickle.load(open('book.pkl','rb'))   
similarity_scores = pickle.load(open('similarity.pkl','rb'))

@app.route('/')
def index():
    return render_template(
        "index.html",
        book_name=list(popular_df['Book-Title'].values),
        author=list(popular_df['Book-Author'].values),
        image=list(popular_df['Image-URL-M'].values),
        votes=list(popular_df['num_ratings'].values),
        rating=list(popular_df['avg_rating'].values)
    )

@app.route('/recommend')
def recommend_ui():
    return render_template('recommend.html')

@app.route('/recommend_books', methods=['POST'])
def recommend():
    user_input = request.form.get('user_input')

    
    if user_input not in pt.index:
        return render_template('recommend.html', data=[], message="Book not found! Try another.")

    index = np.where(pt.index == user_input)[0][0]
    similar_items = sorted(
        list(enumerate(similarity_scores[index])),
        key=lambda x: x[1],
        reverse=True
    )[1:6]  

    data = []
    for i, _ in similar_items:
        temp_df = books[books['Book-Title'] == pt.index[i]]
        book_info = temp_df.drop_duplicates('Book-Title')[['Book-Title','Book-Author','Image-URL-M']].values[0].tolist()
        data.append(book_info)

    return render_template('recommend.html', data=data)

if __name__ == "__main__":
    app.run(debug=True)
