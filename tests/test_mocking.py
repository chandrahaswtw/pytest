from unittest import mock
from src.employee_api import getEmployeeData


@mock.patch("src.employee_api.requests.get")
def test_employee_api(mock_get):
    data = {"id": 1, "name": "John Doe"}

    mock_response = mock.Mock()
    mock_response.json.return_value = data
    mock_response.ok = True
    mock_response.status_code = 200

    mock_get.return_value = mock_response
    assert getEmployeeData(1) == data
