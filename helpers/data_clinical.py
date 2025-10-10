import pandas as pd


def preprocess_clinical():
    clinical_data = pd.read_excel(
        "source-data/CARTOAFAblation_DATA_FINAL_8_4_25_MF.xlsx"
    )

    # columns to keep

    clinical_data["Vascular Disease"] = (
        clinical_data["Cardiovascular Disease (choice=CAD)"]
        | clinical_data["Cardiovascular Disease (choice=MI)"]
        | clinical_data[
            "Cardiovascular Disease (choice=Peripheral Artery Disease)"
        ]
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
            "Procedure date",
            "PVI (+/- Carina and CTI) only",
            "Type of AF (0=paroxysmal, 1=persistent)",
            "First AF/AT ablation?",
            "AF recurrence after blanking period (60 days)?",
            "AF recurrence date",
            "AT recurrence after blanking period (60 days)?",
            "AT recurrence date"
        ]
    ]

    clinical_data.rename(
        columns={"Cardiovascular Disease (choice=CHF)": "CHF"}, inplace=True
    )
    clinical_data.rename(
        columns={"Cardiovascular Disease (choice=HTN)": "HTN"}, inplace=True
    )
    clinical_data.rename(
        columns={
            "Cardiovascular Disease (choice=TIA/CVA/Stroke)": "Stroke TIA"
        },
        inplace=True,
    )

    clinical_data.columns = ["record_id", "mrn", "sex", "age", "bmi", "chf", "htn", "stroke_tia", "vascular_disease", "dm", "ckd",
"procedure_date", "pvi_plus", "persistent_af", "first_ablation", "af_recurrence", "af_recurrence_date", "at_recurrence", "at_recurrence_date"]
    
    return clinical_data


def main():
    # Process the ECGs
    clean_data = preprocess_clinical()

    clean_data.to_csv(
        "processed-data/carto_clinical_processed.csv", index=False
    )


if __name__ == "__main__":
    main()
