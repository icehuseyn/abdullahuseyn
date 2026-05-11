import subprocess
import json
import os
from fastapi import APIRouter, HTTPException

router = APIRouter()


@router.get("/threat-report")
def threat_report():
    try:
        detector_path = "/home/huseyn/ecommerce-max5/ai-detector/detect.js"
        detector_path = os.path.abspath(detector_path)

        result = subprocess.run(
            ["node", detector_path],
            capture_output=True,
            text=True,
            timeout=15
        )

        if result.returncode != 0:
            raise HTTPException(
                status_code=500,
                detail=f"Detector error: {result.stderr}"
            )

        analysis = json.loads(result.stdout)

        return {
            "status": "ok",
            "analysis_per_ip": analysis,
            "total_ips_analysed": len(analysis)
        }

    except FileNotFoundError:
        raise HTTPException(status_code=500, detail="Node.js not found. Make sure Node.js is installed.")
    except json.JSONDecodeError:
        raise HTTPException(status_code=500, detail="Failed to parse detector output.")
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))