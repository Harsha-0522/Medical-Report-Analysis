from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

DATABASE_URL = "mysql+mysqlconnector://root:Galaxy@localhost/MedicalReport"

engine = create_engine(DATABASE_URL)
Base = declarative_base()
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

#blood
class BloodReport(Base):
    __tablename__ = 'blood'
    
    id = Column(Integer, primary_key=True, index=True)
    hemoglobin = Column(String(50))
    hematocrit = Column(String(50))
    rbc = Column(String(50))
    mcv = Column(String(50))
    mch = Column(String(50))
    mchc = Column(String(50))
    rdw = Column(String(50))
    wbc = Column(String(50))
    platelet = Column(String(50))
    serum_iron = Column(String(50))
    tibc = Column(String(50))
    ferritin = Column(String(50))
    transferrin_saturation = Column(String(50))
    vitamin_b12 = Column(String(50))
    folate = Column(String(50))
    reticulocyte = Column(String(50))
    extra = Column(String(500))

class Blood_Summary(Base):
    __tablename__='blood_summary'

    id=Column(Integer, index=True,primary_key=True)
    summary=Column(String(5000))



#urine

class Urine_Report(Base):
    __tablename__ = 'urine'

    id = Column(Integer, primary_key=True, index=True)
    color = Column(String(50))
    appearance = Column(String(50))
    specific_gravity = Column(String(50))
    ph = Column(String(50))
    protein = Column(String(50))
    glucose = Column(String(50))
    ketones = Column(String(50))
    bilirubin = Column(String(50))
    urobilinogen = Column(String(50))
    blood = Column(String(50))
    leukocyte_esterase = Column(String(50))
    nitrites = Column(String(50))
    wbcs = Column(String(50))
    rbcs = Column(String(50))
    epithelial_cells = Column(String(50))
    casts = Column(String(50))
    crystals = Column(String(50))
    bacteria = Column(String(50))
    yeast = Column(String(50))
    mucus = Column(String(50))
    urine_culture = Column(String(50))
    pus_cells = Column(String(50))
    sugar = Column(String(50))
    reaction = Column(String(50))
    albumin = Column(String(50))
    extra = Column(String(500))

class Urin_Summary(Base):
    __tablename__="urine_summary"

    id=Column(Integer, index=True,primary_key=True)
    summary=Column(String(5000))
    
Base.metadata.create_all(bind=engine)
