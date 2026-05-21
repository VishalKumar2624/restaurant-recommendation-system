# Smart Restaurant Recommendation System

A Restaurant Recommendation System developed using Python and Streamlit as part of the Cognifyz Technologies Machine Learning Internship.

The application recommends restaurants based on user preferences such as cuisine, city, ratings, and online delivery availability.

---

## Features

- City-Based Restaurant Recommendations
- Cuisine Filtering
- Minimum Rating Selection
- Online Delivery Filter
- Restaurant Recommendation Cards
- Interactive Streamlit Dashboard
- Clean and Responsive User Interface

---

## Technologies Used

- Python
- Pandas
- Streamlit
- Scikit-learn

---

## Project Structure

```bash
Restaurant_Recommendation_System/
│
├── app.py
├── Dataset.csv
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/Restaurant_Recommendation_System.git
```

Move into the project directory:

```bash
cd Restaurant_Recommendation_System
```

Install the required libraries:

```bash
pip install -r requirements.txt
```

---

## Running the Application

```bash
streamlit run app.py
```

or

```bash
python -m streamlit run app.py
```

---

## Dataset Information

The dataset contains restaurant-related information including:

- Restaurant Name
- City
- Cuisines
- Aggregate Rating
- Average Cost for Two
- Online Delivery Availability
- Votes

---

## Recommendation Logic

The system filters restaurants based on:

- Selected Cuisine
- Selected City
- Minimum Rating
- Online Delivery Preference

Restaurants are then ranked according to:

1. Highest Ratings
2. Highest Number of Votes

This helps users discover restaurants that best match their preferences.

---

## Project Objective

The objective of this project is to build a recommendation system using machine learning concepts and data filtering techniques.

This project was developed for:

- Machine Learning Practice
- Recommendation System Development
- Data Analysis
- Streamlit Application Development

---

## Future Enhancements

- Personalized Recommendations
- Restaurant Image Integration
- Search Functionality
- Restaurant Similarity Engine
- Cloud Deployment

---

## Developed By

**Vishal Kumar**  
Machine Learning Intern  
Cognifyz Technologies

---

## License

This project is intended for educational and internship purposes.