# main.py
import uvicorn
from core.engine import EduPulseEngine

def main():
    engine = EduPulseEngine()
    uvicorn.run(engine.create_app(), host="0.0.0.0", port=8000)

if __name__ == "__main__":
    main()