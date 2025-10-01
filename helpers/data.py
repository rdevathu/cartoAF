import pandas as pd

clinical_data = pd.read_excel(
    "source-data/CARTOAFAblation_DATA_FINAL_8_4_25_MF.xlsx"
)


# columns to keep

clinical_data["Vascular Disease"] = (
    clinical_data["Cardiovascular Disease (choice=CAD)"]
    | clinical_data["Cardiovascular Disease (choice=MI)"]
    | clinical_data["Cardiovascular Disease (choice=Peripheral Artery Disease)"]
    | clinical_data["Cardiac Procedure History (choice=CABG)"]
    | clinical_data["Cardiac Procedure History (choice=PCI)"]
)

clinical_data = clinical_data[
    [
        "Record ID",
        "MRN",
        "Sex",
        "Age",
        "BMI",
        "Cardiovascular Disease (choice=CHF)",
        "Cardiovascular Disease (choice=HTN)",
        "Cardiovascular Disease (choice=TIA/CVA/Stroke)",
        "Vascular Disease",
        "Diabetes Mellitus",
        "CKD",
    ]
]

clinical_data.rename(
    columns={"Cardiovascular Disease (choice=CHF)": "CHF"}, inplace=True
)
clinical_data.rename(
    columns={"Cardiovascular Disease (choice=HTN)": "HTN"}, inplace=True
)
clinical_data.rename(
    columns={"Cardiovascular Disease (choice=TIA/CVA/Stroke)": "Stroke TIA"},
    inplace=True,
)


def preprocess_clinical():
    return clinical_data
