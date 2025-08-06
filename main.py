from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from app.agents.pentest_crew import create_pentest_crew, execute_pentest_directly
from app.database.mongodb import get_database
from datetime import datetime, timezone
import os

app = FastAPI(title="Pentest Automation API")

@app.get("/health")
async def health_check():
    return {"status": "healthy", "message": "API is running"}

@app.post("/test-direct")
async def test_direct_execution(target_url: str):
    """Test endpoint for direct execution without database or PDF generation"""
    try:
        result = execute_pentest_directly(target_url)
        return {"status": "success", "results": result}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/invoke-pentest")
async def invoke_pentest(target_url: str):
    try:
        # Try CrewAI approach first
        try:
            crew = create_pentest_crew()
            result = crew.kickoff({"target_url": target_url})
        except Exception as crew_error:
            print(f"CrewAI failed: {crew_error}, trying direct execution...")
            # Fallback to direct execution
            result = execute_pentest_directly(target_url)
        
        # Store results in MongoDB
        db = get_database()
        report_data = {
            "target_url": target_url,
            "timestamp": datetime.now(timezone.utc),
            "results": result,
            "report_path": f"reports/pentest_{datetime.now().strftime('%Y%m%d_%H%M%S')}.pdf"
        }
        db.pentest_reports.insert_one(report_data)
        
        # Generate PDF report
        from app.utils.pdf_generator import generate_pdf_report
        pdf_path = generate_pdf_report(report_data)
        
        return {"status": "success", "report_path": pdf_path, "results": result}
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/download-report/{report_id}")
async def download_report(report_id: str):
    try:
        db = get_database()
        report = db.pentest_reports.find_one({"_id": report_id})
        
        if not report or not os.path.exists(report["report_path"]):
            raise HTTPException(status_code=404, detail="Report not found")
            
        return FileResponse(report["report_path"])
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))
