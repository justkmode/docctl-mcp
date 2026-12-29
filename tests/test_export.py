import importlib.util
from pathlib import Path

# scripts/ is not a package, so load export_demo.py by its path
SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "export_demo.py"
spec = importlib.util.spec_from_file_location("export_demo", SCRIPT)
export_demo = importlib.util.module_from_spec(spec)
spec.loader.exec_module(export_demo)


def test_demo_data_uses_the_real_sample_projects():
    data = export_demo.build_demo_data()
    assert data["naming"]["total"] == 21
    assert 0 < data["naming"]["compliant"] < 21  # some mistakes are planted on purpose
    assert data["cde"]["counts"] == {"WIP": 3, "SHARED": 2, "PUBLISHED": 2}
    assert len(data["cde"]["rows"]) == 6
    assert data["cde"]["with_findings"] == 5
    # Master document list of the delivery sample (read only: nothing is written)
    assert data["master"]["summary"]["files"] == 15
    assert len(data["master"]["rows"]) == 15
