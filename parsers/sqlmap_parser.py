import re
from typing import Dict, Any

class SqlmapParser:
    def parse(self, output: str) -> Dict[str, Any]:
        results = {"injections": [], "database": None}
        
        # Detect injection points
        points = re.findall(r"Place:\s+([^\n]+)\nParameter:\s+([^\n]+)\nType:\s+([^\n]+)", output)
        for place, param, itype in points:
            results["injections"].append({
                "place": place.strip(),
                "parameter": param.strip(),
                "type": itype.strip()
            })
            
        db_match = re.search(r"back-end DBMS:\s+([^\n]+)", output)
        if db_match:
            results["database"] = db_match.group(1).strip()
            
        return results
