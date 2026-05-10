import requests
from typing import List, Dict, Any

class CVELookup:
    """Lookup CVE details from NVD API or similar sources."""
    
    def __init__(self):
        self.base_url = "https://services.nvd.nist.gov/rest/json/cves/2.0"

    def search_by_id(self, cve_id: str) -> Dict[str, Any]:
        """Recherche une CVE spécifique par son ID."""
        try:
            response = requests.get(f"{self.base_url}?cveId={cve_id}", timeout=10)
            if response.status_code == 200:
                data = response.json()
                vulnerabilities = data.get("vulnerabilities", [])
                if vulnerabilities:
                    cve_data = vulnerabilities[0].get("cve", {})
                    return {
                        "id": cve_id,
                        "description": cve_data.get("descriptions", [{}])[0].get("value", "N/A"),
                        "metrics": cve_data.get("metrics", {})
                    }
            return {"error": "CVE not found or API error"}
        except Exception as e:
            return {"error": str(e)}

    def search_by_keyword(self, keyword: str) -> List[Dict[str, Any]]:
        """Recherche des CVE par mot-clé (ex: service name)."""
        try:
            response = requests.get(f"{self.base_url}?keywordSearch={keyword}", timeout=10)
            if response.status_code == 200:
                data = response.json()
                results = []
                for item in data.get("vulnerabilities", [])[:5]: # Top 5 results
                    cve = item.get("cve", {})
                    results.append({
                        "id": cve.get("id"),
                        "description": cve.get("descriptions", [{}])[0].get("value", "N/A")
                    })
                return results
            return []
        except Exception:
            return []
