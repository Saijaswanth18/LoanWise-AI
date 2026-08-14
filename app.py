import gradio as gr
import pickle


# Load trained model
with open("loan_model.pkl", "rb") as file:
    model = pickle.load(file)


def predict_loan(
    gender,
    married,
    dependents,
    education,
    self_employed,
    applicant_income,
    coapplicant_income,
    loan_amount,
    loan_term,
    credit_history,
    property_area
):

    # Encode categorical values
    gender = 1 if gender == "Male" else 0

    married = 1 if married == "Yes" else 0

    education = 0 if education == "Graduate" else 1

    self_employed = 1 if self_employed == "Yes" else 0

    # Encode property area
    if property_area == "Rural":
        property_area = 0
    elif property_area == "Semiurban":
        property_area = 1
    else:
        property_area = 2

    # Feature engineering
    total_income = applicant_income + coapplicant_income
    emi = loan_amount / loan_term

    # Prepare input
    data = [[
        gender,
        married,
        dependents,
        education,
        self_employed,
        applicant_income,
        coapplicant_income,
        loan_amount,
        loan_term,
        credit_history,
        property_area,
        total_income,
        emi
    ]]

    # Prediction
    prediction = model.predict(data)[0]

    if prediction == 1:
        return "✅ Loan Approved"
    else:
        return "❌ Loan Rejected"


# Gradio interface
demo = gr.Interface(
    fn=predict_loan,
    inputs=[
        gr.Dropdown(
            ["Male", "Female"],
            label="Gender"
        ),

        gr.Dropdown(
            ["Yes", "No"],
            label="Married"
        ),

        gr.Number(
            label="Dependents"
        ),

        gr.Dropdown(
            ["Graduate", "Not Graduate"],
            label="Education"
        ),

        gr.Dropdown(
            ["Yes", "No"],
            label="Self Employed"
        ),

        gr.Number(
            label="Applicant Income"
        ),

        gr.Number(
            label="Coapplicant Income"
        ),

        gr.Number(
            label="Loan Amount"
        ),

        gr.Number(
            label="Loan Term"
        ),

        gr.Dropdown(
            [1, 0],
            label="Credit History"
        ),

        gr.Dropdown(
            ["Urban", "Semiurban", "Rural"],
            label="Property Area"
        )
    ],

    outputs=gr.Textbox(
        label="Loan Prediction"
    ),

    title="🏦 LoanWise - Loan Approval Prediction System",

    description=(
        "Enter applicant details to predict whether "
        "the loan is likely to be approved."
    )
)


if __name__ == "__main__":
    demo.launch()