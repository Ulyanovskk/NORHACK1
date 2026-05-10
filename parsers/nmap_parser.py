import re
from typing import Dict, Any
import xml.etree.ElementTree as ET

class NmapParser:
    """Parse l'output Nmap (XML ou Texte)."""
    
    def parse(self, output: str) -> Dict[str, Any]:
        if "<?xml" in output:
            return self._parse_xml(output)
        return self._parse_text(output)

    def _parse_xml(self, xml_content: str) -> Dict[str, Any]:
        try:
            root = ET.fromstring(xml_content)
            results = {"ports": {}, "target": None}
            
            for host in root.findall('host'):
                addr = host.find('address').attrib.get('addr')
                results["target"] = addr
                
                for port in host.find('ports').findall('port'):
                    port_id = port.attrib.get('portid')
                    state = port.find('state').attrib.get('state')
                    service = port.find('service')
                    service_name = service.attrib.get('name') if service is not None else "unknown"
                    
                    if state == "open":
                        results["ports"][port_id] = service_name
            return results
        except Exception:
            return self._parse_text(xml_content)

    def _parse_text(self, text: str) -> Dict[str, Any]:
        results = {"ports": {}, "target": None}
        
        # Regex pour IP
        ip_match = re.search(r"Nmap scan report for ([^\s]+)", text)
        if ip_match:
            results["target"] = ip_match.group(1)
            
        # Regex pour ports ouverts (ex: 80/tcp open  http)
        port_lines = re.findall(r"(\d+)/(tcp|udp)\s+open\s+([^\s]+)", text)
        for port_id, _, service in port_lines:
            results["ports"][port_id] = service
            
        return results
