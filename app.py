import streamlit as st
import pandas as pd
import joblib
import matplotlib.pyplot as plt
import numpy as np
from sklearn.preprocessing import StandardScaler # Import StandardScaler

<<<<<<< HEAD
# Add at the top after imports
try:
    data = pd.read_csv('creditcard.csv')
except FileNotFoundError:
    data = None


=======
>>>>>>> b2bb132b54e85a8ff6d82c7af8afa01ef7c96a3c
st.title("Credit Card Fraud Detection Dashboard")

st.write("""
This dashboard demonstrates a credit card fraud detection project.
It includes an explanation of the project, a comparison of different machine learning models,
and an interactive section for making predictions.
""")

st.header("Project Explanation")
st.write("""
This project aims to build a machine learning model to detect fraudulent credit card transactions.
The dataset used contains transactions with features transformed using PCA, and the target variable 'Class' indicates whether a transaction is fraudulent (1) or not (0).
Due to the highly imbalanced nature of the dataset (very few fraudulent transactions compared to normal ones),
oversampling techniques (specifically SMOTE) were used to balance the dataset before training the models.
""")

st.header("Dataset Preview")
# Assuming 'data' dataframe is available from previous steps
# In a real Streamlit app, you would load the data here.
# For this example, we'll show a placeholder or assume data is loaded.
# For the purpose of generating the code, we will assume 'data' is loaded.

try:
    st.write("First 5 rows of the dataset:")
    # Using the 'data' dataframe that was loaded and processed in the notebook
    st.dataframe(data.head())

    st.write("Last 5 rows of the dataset:")
    # Using the 'data' dataframe
    st.dataframe(data.tail())

    st.write("Dataset shape:")
    # Using the 'data' dataframe
    st.write(data.shape)

    st.write("Class distribution:")
    # Using the 'data' dataframe
    st.write(data['Class'].value_counts())
except NameError:
    st.warning("Data not loaded. Please load the creditcard.csv file in your environment.")


<<<<<<< HEAD
# st.header("Model Comparison")
# # Assuming 'results' and plotting code are available from previous steps
# # In a real Streamlit app, you would generate or load the results and plot here.
# # For the purpose of generating the code, we will assume 'results' and plotting code are available.

# try:
#     st.write("Comparison of different classification models based on various metrics:")

#     metrics = ["Accuracy", "Precision", "Recall", "F1 Score"]
#     models = list(results.keys())

#     x = np.arange(len(models))
#     width = 0.15

#     fig, ax = plt.subplots(2, 2, figsize=(14, 10))
#     fig.suptitle('Model Comparison', fontsize=16)

#     for i, metric in enumerate(metrics):
#         row = i // 2
#         col = i % 2
#         ax[row, col].bar(x + i*width, [results[model][metric] for model in models], width, label=metric)
#         ax[row, col].set_ylabel(metric)
#         ax[row, col].set_title(f'{metric} Comparison')
#         ax[row, col].set_xticks(x + width*(len(metrics)-1)/2) # Adjust xticks to center the labels
#         ax[row, col].set_xticklabels(models, rotation=45, ha='right')
#         ax[row, col].legend()

#     plt.tight_layout(rect=[0, 0.03, 1, 0.95])
#     # Display the figure using st.pyplot()
#     st.pyplot(fig)

# except NameError:
#     st.warning("Model comparison results or plotting code not available. Please ensure 'results' and 'fig' are generated.")
=======
st.header("Model Comparison")
# Assuming 'results' and plotting code are available from previous steps
# In a real Streamlit app, you would generate or load the results and plot here.
# For the purpose of generating the code, we will assume 'results' and plotting code are available.

try:
    st.write("Comparison of different classification models based on various metrics:")

    metrics = ["Accuracy", "Precision", "Recall", "F1 Score"]
    models = list(results.keys())

    x = np.arange(len(models))
    width = 0.15

    fig, ax = plt.subplots(2, 2, figsize=(14, 10))
    fig.suptitle('Model Comparison', fontsize=16)

    for i, metric in enumerate(metrics):
        row = i // 2
        col = i % 2
        ax[row, col].bar(x + i*width, [results[model][metric] for model in models], width, label=metric)
        ax[row, col].set_ylabel(metric)
        ax[row, col].set_title(f'{metric} Comparison')
        ax[row, col].set_xticks(x + width*(len(metrics)-1)/2) # Adjust xticks to center the labels
        ax[row, col].set_xticklabels(models, rotation=45, ha='right')
        ax[row, col].legend()

    plt.tight_layout(rect=[0, 0.03, 1, 0.95])
    # Display the figure using st.pyplot()
    st.pyplot(fig)

except NameError:
    st.warning("Model comparison results or plotting code not available. Please ensure 'results' and 'fig' are generated.")
>>>>>>> b2bb132b54e85a8ff6d82c7af8afa01ef7c96a3c


st.header("Model Inference")
st.write("Enter the features of a transaction to predict if it is fraudulent.")

# Assuming the scaler and model are saved as 'scaler.pkl' and 'credit_card_model.pkl'
# In a real Streamlit app, you would load them here.
try:
    # Load the trained model
    model = joblib.load("credit_card_model.pkl")
    # Load the scaler used for 'Amount'
    scaler = joblib.load("scaler.pkl")

    st.write("Model and scaler loaded successfully.")

    # Create input fields for each feature (V1 to V28 and Amount)
    input_features = []
    st.subheader("Enter Feature Values")

    # Assuming the order of features is V1-V28, then Amount
    feature_names = [f'V{i}' for i in range(1, 29)] + ['Amount']

    for feature_name in feature_names:
        value = st.number_input(f"Enter value for {feature_name}:", value=0.0, format="%.6f")
        input_features.append(value)

    if st.button("Predict"):
        # Create a DataFrame from the input features
        input_data = pd.DataFrame([input_features], columns=feature_names)

        # Scale the 'Amount' feature
        input_data['Amount'] = scaler.transform(pd.DataFrame(input_data['Amount']))

        # Make prediction
        prediction = model.predict(input_data)

        st.subheader("Prediction Result")
        if prediction[0] == 0:
            st.success("Normal Transaction")
        else:
            st.error("Fraudulent Transaction")

except FileNotFoundError:
    st.error("Model file (credit_card_model.pkl) or scaler file (scaler.pkl) not found. Please train and save the model and scaler.")
except NameError:
    st.error("Model or scaler not loaded. Please ensure they are saved and loaded correctly in the notebook environment.")
except Exception as e:
    st.error(f"An error occurred during prediction: {e}")
