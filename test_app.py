import re
from app import app

base = dict(sex="male", region="northeast", smoker="no", children="0")
cases = {
    "Valid 1": dict(base, age="49", bmi="22.515"),
    "Valid 2": dict(base, age="30", bmi="31.5", smoker="yes", region="southeast", sex="female", children="2"),
    "Invalid": dict(base, age="abc", bmi="500"),
}
client = app.test_client()
for name, data in cases.items():
    response = client.post("/", data=data)
    html = response.get_data(as_text=True)
    result = re.findall(r"Estimated charges: [-\d,.]+", html) or re.findall(r"<li>(.*?)</li>", html)
    assert response.status_code == 200
    assert ("Estimated charges" in html) == (name != "Invalid")
    print(name, data, "->", result)
print("All tests passed")
