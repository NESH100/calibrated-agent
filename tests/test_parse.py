from pathlib import Path
from calibrated_agent.parse import parse_notice

FIXTURE = Path(__file__).parent / "fixtures" / "845925-2026.xml"

def test_three_fields():
    facts = parse_notice(FIXTURE.read_bytes())
    assert facts["buyer_name"] == "Stadtwerke Konstanz GmbH"
    assert facts["deadline"] == "2027-01-11"
    assert facts["price_weight"] == 70.0

    

    
