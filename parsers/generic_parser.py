from typing import Dict, Any

class GenericParser:
    """Parser de repli pour les outils non encore supportés spécifiquement."""
    
    def parse(self, output: str) -> Dict[str, Any]:
        # Extraction basique de lignes intéressantes
        lines = output.split('\n')
        interesting = [l.strip() for l in lines if any(x in l.lower() for x in ["vuln", "found", "critical", "exploit", "password", "user"])]
        
        return {
            "raw_summary": output[:500] + "...",
            "interesting_lines": interesting[:10],
            "line_count": len(lines)
        }
