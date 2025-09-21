🏠 Indian House Price Predictor

A simple and interactive web application built with Streamlit to predict house prices in major Indian cities. This project uses a Linear Regression model trained on synthetically generated data to provide price estimations.

A placeholder for a screenshot of your running application.
✨ Features

    Interactive UI: A clean and user-friendly interface to input house details.

    Dynamic Predictions: Get real-time price estimates based on your inputs.

    Multiple Cities: Supports price prediction for major Indian cities like Mumbai, Delhi, Bangalore, and more.

    Self-Contained: The model is trained on a synthetically generated dataset, making the project self-contained and easy to run without needing an external CSV file.

    Data Transparency: Includes an option to view a sample of the data used for training the model.

🛠️ Technology Stack

This project is built using the following core technologies:

    Python: The core programming language.

    Streamlit: For creating and serving the web application.

    Pandas & NumPy: For data generation, manipulation, and handling.

    Scikit-learn: For training the Linear Regression model.

⚙️ How It Works

The application's logic is self-contained within the main.py script and is broken down into three main parts:

    Data Generation: The generate_synthetic_data() function programmatically creates a Pandas DataFrame with 1000 sample entries. It generates plausible data for features like Location, BHK_Type, Sqft, Bedrooms, and Bathrooms. The Price_Lakhs is then calculated as a function of these features with some added randomness to simulate a real-world dataset.

    Model Training: The train_model() function takes this synthetic data, preprocesses it (using one-hot encoding for the Location feature), and trains a LinearRegression model. The Streamlit decorator @st.cache_data is used to cache the trained model, ensuring it doesn't need to retrain on every user interaction, which significantly speeds up the app.

    Prediction Interface: The Streamlit GUI collects user inputs (City, BHK, Square Footage). When the user clicks the "Predict Price" button, these inputs are converted into a format the model understands (a one-hot encoded DataFrame row) and are fed to the trained model to generate a price prediction.

🚀 Getting Started

To run this project on your local machine, please follow the steps below.
1. Prerequisites

    Python 3.8 or higher

    pip (Python package installer)

2. Installation & Setup

    Clone the repository:

    git clone [https://github.com/AniketAish/PRODIGY_ML_04.git](https://github.com/AniketAish/PRODIGY_ML_04.git)
    cd PRODIGY_ML_04

    Create a virtual environment (recommended):

        On macOS/Linux:

        python3 -m venv venv
        source venv/bin/activate

        On Windows:

        python -m venv venv
        .\venv\Scripts\activate

    Install the required packages:
    Create a file named requirements.txt in the project directory and add the following lines to it:

    streamlit
    pandas
    numpy
    scikit-learn

    Now, install them using pip:

    pip install -r requirements.txt

    Run the Streamlit application:

    streamlit run main.py

    Your web browser should automatically open to the application's URL (usually http://localhost:8501).

📋 How to Use

Once the application is running:

    Select a City from the dropdown menu.

    Choose the Flat Size (BHK) from the options.

    Enter the Square Footage of the property.

    Click the "Predict Price" button.

    The estimated price will be displayed on the screen.

📄 License

This project is licensed under the MIT License. See the LICENSE file for more details.
