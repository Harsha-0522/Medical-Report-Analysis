
from fastapi import FastAPI, HTTPException, Depends, File, UploadFile
from sqlalchemy.orm import Session
from pydantic import BaseModel
from typing import Optional
from models import BloodReport, SessionLocal, Blood_Summary, Urin_Summary, Urine_Report
from fastapi.middleware.cors import CORSMiddleware


import google.generativeai as genai
from sqlalchemy.orm import Session
from models import SessionLocal

from PIL import Image
from fastapi.responses import JSONResponse
import io

app = FastAPI()

origins = [
    "http://localhost",  
    "http://localhost:8000",
    "*", 
]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
    
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def root():
    return {"message": "Medical Record Server"}


#blood


class Report(BaseModel):
    hemoglobin: Optional[str] = None
    hematocrit: Optional[str] = None
    rbc: Optional[str] = None
    mcv: Optional[str] = None
    mch: Optional[str] = None
    mchc: Optional[str] = None
    rdw: Optional[str] = None
    wbc: Optional[str] = None
    platelet: Optional[str] = None
    serum_iron: Optional[str] = None
    tibc: Optional[str] = None
    ferritin: Optional[str] = None
    transferrin_saturation: Optional[str] = None
    vitamin_b12: Optional[str] = None
    folate: Optional[str] = None
    reticulocyte: Optional[str] = None
    extra: Optional[str]=None

class Summ(BaseModel):
    id:Optional[int]=None
    summary:Optional[str]=None

@app.post("/record/blood/")
def add_data(report: Report, db: Session = Depends(get_db)):
    db_report = BloodReport(
        hemoglobin=report.hemoglobin,
        hematocrit=report.hematocrit,
        rbc=report.rbc,
        mcv=report.mcv,
        mch=report.mch,
        mchc=report.mchc,
        rdw=report.rdw,
        wbc=report.wbc,
        platelet=report.platelet,
        serum_iron=report.serum_iron,
        tibc=report.tibc,
        ferritin=report.ferritin,
        transferrin_saturation=report.transferrin_saturation,
        vitamin_b12=report.vitamin_b12,
        folate=report.folate,
        reticulocyte=report.reticulocyte,
        extra=report.extra,        
    )

    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    return db_report


@app.get("/record/blood/{blood_id}")
def get_report(blood_id: int, db: Session = Depends(get_db)):
    report = db.query(BloodReport).filter(BloodReport.id == blood_id).first()
    if report is None:
        raise HTTPException(status_code=404, detail="Blood report not found")
    return report


@app.get("/record/blood/")
def get_all_reports(db: Session = Depends(get_db)):
    reports = db.query(BloodReport).all()
    return reports

@app.post("/record/result/")
def add_result(id_summary: int, result: str, db: Session = Depends(get_db)):
    db_report = Blood_Summary(
        id=id_summary,
        summary=result
    )
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    return db_report




@app.get("/summary/blood")
def get_blood_summary(db: Session = Depends(get_db)):

    latest_report = db.query(BloodReport).order_by(BloodReport.id.desc()).first()
    if latest_report is None:
        raise HTTPException(status_code=404, detail="No blood reports found")
    id = latest_report.id

    db: Session = SessionLocal()
    try:
        report = get_report(id, db)
        if report:
            report_dict = {
                "hemoglobin": report.hemoglobin,
                "hematocrit": report.hematocrit,
                "rbc": report.rbc,
                "mcv": report.mcv,
                "mch": report.mch,
                "mchc": report.mchc,
                "rdw": report.rdw,
                "wbc": report.wbc,
                "platelet": report.platelet,
                "serum_iron": report.serum_iron,
                "tibc": report.tibc,
                "ferritin": report.ferritin,
                "transferrin_saturation": report.transferrin_saturation,
                "vitamin_b12": report.vitamin_b12,
                "folate": report.folate,
                "reticulocyte": report.reticulocyte,
                "extra": report.extra,               
                }
        else:
            print("Report not found.")
    finally:
        db.close()

    genai.configure(api_key="#applicable Gemini API key") # Removed api key from here.
    model = genai.GenerativeModel("gemini-1.5-flash-latest")
    data = str(report_dict)
    promt = (
            data
            + "summarise this and find the problem and disease condition in consise manner and in a about 150 words in a way a non medical proffessional can understan"
        )
    response = model.generate_content(promt)
    summary=response.text

    add_result(id, summary, db)

    return summary


# urine

class UrineReport(BaseModel):
    color: Optional[str] = None
    appearance: Optional[str] = None
    specific_gravity: Optional[str] = None
    ph: Optional[str] = None
    protein: Optional[str] = None
    glucose: Optional[str] = None
    ketones: Optional[str] = None
    bilirubin: Optional[str] = None
    urobilinogen: Optional[str] = None
    blood: Optional[str] = None
    leukocyte_esterase: Optional[str] = None
    nitrites: Optional[str] = None
    wbcs: Optional[str] = None
    rbcs: Optional[str] = None
    epithelial_cells: Optional[str] = None
    casts: Optional[str] = None
    crystals: Optional[str] = None
    bacteria: Optional[str] = None
    yeast: Optional[str] = None
    mucus: Optional[str] = None
    urine_culture: Optional[str] = None
    pus_cells: Optional[str]=None
    sugar: Optional[str]=None
    reaction: Optional[str]=None
    albumin: Optional[str]=None
    extra: Optional[str]=None

class UrineSummary(BaseModel):
    id: Optional[int] = None
    summary: Optional[str] = None

@app.post("/record/urine/")
def add_urine_data(report: UrineReport, db: Session = Depends(get_db)):
    db_report = Urine_Report(
        color=report.color,
        appearance=report.appearance,
        specific_gravity=report.specific_gravity,
        ph=report.ph,
        protein=report.protein,
        glucose=report.glucose,
        ketones=report.ketones,
        bilirubin=report.bilirubin,
        urobilinogen=report.urobilinogen,
        blood=report.blood,
        leukocyte_esterase=report.leukocyte_esterase,
        nitrites=report.nitrites,
        wbcs=report.wbcs,
        rbcs=report.rbcs,
        epithelial_cells=report.epithelial_cells,
        casts=report.casts,
        crystals=report.crystals,
        bacteria=report.bacteria,
        yeast=report.yeast,
        mucus=report.mucus,
        urine_culture=report.urine_culture,
        pus_cells=report.pus_cells,
        sugar=report.sugar,
        reaction=report.reaction,
        albumin=report.albumin,
        extra=report.extra,
    )

    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    return db_report

@app.get("/record/urine/{urine_id}")
def get_urine_report(urine_id: int, db: Session = Depends(get_db)):
    report = db.query(Urine_Report).filter(Urine_Report.id == urine_id).first()
    if report is None:
        raise HTTPException(status_code=404, detail="Urine report not found")
    return report


@app.get("/record/urine/")
def get_all_urine_reports(db: Session = Depends(get_db)):
    try:
        reports = db.query(Urine_Report).all()
        if not reports:
            raise HTTPException(status_code=404, detail="No urine reports found")
        return reports
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error retrieving urine reports: {str(e)}")




@app.post("/record/urine/result/")
def add_urine_result(id_summary: int, result: str, db: Session = Depends(get_db)):
    db_report = Urin_Summary(
        id=id_summary,
        summary=result
    )
    db.add(db_report)
    db.commit()
    db.refresh(db_report)
    return db_report

@app.get("/summary/urine")
def get_urine_summary(db: Session = Depends(get_db)):
    latest_report = db.query(Urine_Report).order_by(Urine_Report.id.desc()).first()
    if latest_report is None:
        raise HTTPException(status_code=404, detail="No urine reports found")
    
    id = latest_report.id

    db: Session = SessionLocal()
    try:
        report = get_urine_report(id, db)
        if report:
            report_dict = {
                "color": report.color,
                "appearance": report.appearance,
                "specific_gravity": report.specific_gravity,
                "ph": report.ph,
                "protein": report.protein,
                "glucose": report.glucose,
                "ketones": report.ketones,
                "bilirubin": report.bilirubin,
                "urobilinogen": report.urobilinogen,
                "blood": report.blood,
                "leukocyte_esterase": report.leukocyte_esterase,
                "nitrites": report.nitrites,
                "wbcs": report.wbcs,
                "rbcs": report.rbcs,
                "epithelial_cells": report.epithelial_cells,
                "casts": report.casts,
                "crystals": report.crystals,
                "bacteria": report.bacteria,
                "yeast": report.yeast,
                "mucus": report.mucus,
                "urine_culture": report.urine_culture,
                "pus_cells": report.pus_cells,
                "sugar": report.sugar,
                "reaction": report.reaction,
                "albumin": report.albumin,
                "Extra": report.extra
            }
        else:
            raise HTTPException(status_code=404, detail="Urine report not found")
    finally:
        db.close()

    genai.configure(api_key="#applicable Gemini API key")  # Removed api key from here.
    model = genai.GenerativeModel("gemini-1.5-flash-latest")
    
    data = str(report_dict)
    prompt = (
        data
        + " Summarize this urine test report, highlight any abnormalities, and explain potential health implications in about 150 words in a way that a non-medical professional can understand."
    )
    
    response = model.generate_content(prompt)
    summary = response.text

    add_urine_result(id, summary, db)

    return summary

#image
@app.post("/record/image/")
async def process_report_image(file: UploadFile = File(...)):
    genai.configure(api_key="#applicable Gemini API key") # Removed api key from here.
    try:
        image_data = await file.read()
        image = Image.open(io.BytesIO(image_data))

        response = genai.GenerativeModel("gemini-1.5-flash").generate_content(
            ["Based on the medical report analyse the abnormalities the problem and describe it in a single paragraph (250 words) for a non-medical professional.", image]
        )

        return JSONResponse(content={"description": response.text})
    except Exception as e:
        return JSONResponse(content={"error": str(e)}, status_code=500)


