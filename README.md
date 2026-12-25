# 🎬 Movie Recommendation System

A content-based Movie Recommendation System built using Python and Machine Learning. The application recommends movies based on similarity between movie features using **Cosine Similarity**. It also integrates the TMDB API to fetch and display movie posters.

## 📌 Project Overview

Finding movies that match individual interests can be challenging when there are thousands of choices available.

This project provides movie recommendations based on the similarity of movie characteristics, helping users discover movies related to their selected titles.

## 🎯 Project Objectives

- Build a content-based movie recommendation system.
- Apply Cosine Similarity to calculate movie similarities.
- Process and manipulate movie datasets using Pandas.
- Store and retrieve processed data using Pickle.
- Build an interactive application using Streamlit.
- Integrate the TMDB API to retrieve movie posters dynamically.

## 🛠️ Technologies Used

| Technology | Purpose |
| Python | Core programming language |
| Machine Learning | Content-based recommendation |
| Pandas | Data manipulation and preprocessing |
| Cosine Similarity | Measuring similarity between movies |
| Pickle | Saving and loading processed objects |
| AST | Parsing structured data from strings |
| Streamlit | Interactive web application |
| TMDB API | Fetching movie posters |

## ⚙️ How It Works

1. **Data Processing:** Movie datasets are loaded and processed using Pandas.
2. **Feature Processing:** Movie information is converted into a suitable representation for similarity calculations.
3. **Similarity Calculation:** Cosine Similarity is used to measure similarities between movies.
4. **Recommendation:** The application retrieves movies with the highest similarity scores to the selected movie.
5. **Poster Integration:** The TMDB API retrieves movie posters for the recommended titles.
6. **User Interface:** Streamlit displays the recommendations through an interactive application.

## 🏗️ Project Architecture

``` text
Movie Dataset
      |
      v
Data Preprocessing
      |
      v
Feature Representation
      |
      v
Cosine Similarity
      |
      v
Pickle Storage
      |
      v
Recommendation Engine
      |
      v
TMDB API ----> Movie Posters
      |
      v
Streamlit Application
```

## 🚀 Key Features

- Content-based movie recommendations.
- Cosine Similarity-based matching.
- Interactive movie selection.
- Dynamic movie poster retrieval through TMDB.
- User-friendly Streamlit interface.

## 💻 Installation and Setup

### 1\. Clone the repository

``` bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd movie-recommendation-system
```

### 2\. Install dependencies

``` bash
pip install -r requirements.txt
```

### 3\. Configure TMDB API

Obtain your own TMDB API key and configure it using Streamlit secrets.

Create:

`.streamlit/secrets.toml`

``` toml
TMDB_API_KEY = "YOUR_API_KEY"
```

Do not upload your API key or secrets file to GitHub.

### 4\. Run the application

``` bash
streamlit run app.py
```

## 📸 Application Screenshots


screenshots/Movie-recommendation-screenshot1.png.jpg

## 📚 Skills Demonstrated

- Python programming
- Data preprocessing and manipulation
- Content-based recommendation systems
- Machine Learning concepts
- Similarity measurement
- API integration
- Data serialisation using Pickle
- Interactive application development

## 🔮 Future Improvements

- Add genre-based filtering.
- Improve recommendation quality through additional movie features.
- Add user ratings and feedback.
- Explore collaborative filtering.
- Deploy the application publicly.

## 👨‍💻 Author

**Jigar Kansara**

Aspiring Data Analyst | Finance \& Data Analytics | Python | Machine Learning | Power BI

---

*This project was developed as part of my practical learning journey in Data Analytics and Machine Learning.*
